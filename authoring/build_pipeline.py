"""Generate reviewable Graylog rule sources; does not contact a server."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'graylog'
OUT.mkdir(exist_ok=True)
RULES = OUT / 'rules'
RULES.mkdir(exist_ok=True)
stages = {i: [] for i in range(9)}
sources = []

def rule(name, stage, condition, actions):
    # FieldAccessExpression has type Object, not LogicalExpression in 7.1.9.
    # Always compare regex.matches explicitly before using AND/OR/NOT.
    condition = re.sub(r'NOT (regex\(.*?\.matches)', r'(\1 == false)', condition)
    condition = re.sub(r'\.matches(?!\s*==)', '.matches == true', condition)
    source = f'rule "{name}"\nwhen\n  {condition}\nthen\n' + '\n'.join('  '+line for line in actions) + '\nend\n'
    (RULES / (name+'.txt')).write_text(source, encoding='utf-8')
    sources.append(source)
    stages[stage].append(name)

def q(s):
    return json.dumps(s, ensure_ascii=False)

vendor = 'has_field("axgate_vendor")'
rule('axgate_00_initialize', 0, 'has_field("message")', [
    'set_field("axgate_vendor", "AXGATE");',
    'set_field("axgate_parser_version", "1.4");',
    'set_field("axgate_parse_status", "unrecognized");',
    'set_field("axgate_log_type", "unknown");'])

# A keepalive rule ensures optional parsers never stop subsequent stages.
for stage in range(1,6):
    rule(f'axgate_{stage}0_continue',stage,vendor,['set_field("axgate_vendor", "AXGATE");'])

pattern = r'(?s)(?:^|\s)(?:[A-Za-z0-9_.-]+(?:\[[0-9]+\])?:\s*)?(ver:[0-9]+,.*)$'
rule('axgate_11_find_record',1, vendor+' AND regex('+q(pattern)+', to_string($message.message)).matches',[
    'let r = regex('+q(pattern)+', to_string($message.message), ["record"]);',
    'set_field("axgate_record", to_string(r["record"]));',
    'set_field("axgate_parse_status", "partial");'])

program_pattern=r'(?:^|\s)(kernel|audit|dhcpd|IMI)(?:\[[0-9]+\])?:\s*ver:'
rule('axgate_12_program_message',1,vendor+' AND regex('+q(program_pattern)+', to_string($message.message)).matches',[
    'let r = regex('+q(program_pattern)+', to_string($message.message), ["program"]);',
    'set_field("axgate_program", to_string(r["program"]));'])
rule('axgate_13_program_full_message',1,vendor+' AND has_field("full_message") AND NOT regex('+q(program_pattern)+', to_string($message.message)).matches AND regex('+q(program_pattern)+', to_string($message.full_message)).matches',[
    'let r = regex('+q(program_pattern)+', to_string($message.full_message), ["program"]);',
    'set_field("axgate_program", to_string(r["program"]));'])
rule('axgate_24_program_metadata',2,'NOT has_field("axgate_program") AND has_field("application_name")',[
    'set_field("axgate_program", to_string($message.application_name));'])
for index,tail in enumerate(['message','action','msg'],1):
    record_pattern = r'(?s)^(.*?),'+tail+':(.*)$'
    header={'message':'stime','action':'time','msg':'msg'}[tail]
    exclusions=' AND regex('+q('^ver:[0-9]+,'+header+':')+', to_string($message.axgate_record)).matches'
    actions=[
        'let r = regex('+q(record_pattern)+', to_string($message.axgate_record), ["kv", "detail"]);',
        'let safe_kv = regex_replace("(^|,)connect-reason:", to_string(r["kv"]), "$1connect_reason:");',
        'let fields = key_value(value: safe_kv, delimiters: ",", kv_delimiters: ":", ignore_empty_values: false, allow_dup_keys: true, handle_dup_keys: "take_first");',
        'set_fields(fields: fields, prefix: "axgate_");',
        'set_field("axgate_detail", to_string(r["detail"]));',
        'set_field("axgate_detail_kind", '+q(tail)+');',
        'set_field("axgate_parse_status", "partial");']
    if tail!='message':
        actions.append('set_field("axgate_'+tail+'", to_string(r["detail"]));')
    rule('axgate_2'+str(index)+'_extract_'+tail,2,'has_field("axgate_record")'+exclusions+' AND regex('+q(record_pattern)+', to_string($message.axgate_record)).matches',actions)

from parser_schema import NUMERIC_FIELDS as numeric
for k,dest in numeric.items():
    rule('axgate_3_num_'+k,3,'has_field("axgate_'+k+'") AND regex("^[0-9]{1,18}$", to_string($message.axgate_'+k+')).matches',[
        f'set_field("axgate_{dest}", to_long($message.axgate_{k}));'])

for k,dest in {'src':'source_ip','dst':'destination_ip','nat_src':'source_nat_ip','nat_dst':'destination_nat_ip','host':'client_ip','local_addr':'tunnel_local_ip','remote_addr':'tunnel_remote_ip'}.items():
    rule('axgate_3_ip_'+k,3,'has_field("axgate_'+k+'") AND to_string($message.axgate_'+k+') != "0.0.0.0" AND is_ip(to_ip($message.axgate_'+k+'))',[
        f'set_field("axgate_{dest}", to_ip($message.axgate_{k}));'])

for k,dest in [('nat_src','source_nat_ip'),('nat_dst','destination_nat_ip')]:
    rule('axgate_3_zero_'+k,3,'has_field("axgate_'+k+'") AND to_string($message.axgate_'+k+') == "0.0.0.0"',[
        'set_field("axgate_'+dest+'", to_ip("0.0.0.0"));'])

for k,dest in {'stime':'session_start','etime':'session_end','time':'event_time'}.items():
    date_pattern = r'^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}$'
    rule('axgate_3_time_'+k,3,'has_field("axgate_'+k+'") AND regex('+q(date_pattern)+', to_string($message.axgate_'+k+')).matches',[
        f'let d = parse_date(value: to_string($message.axgate_{k}), pattern: "yyyy-MM-dd HH:mm:ss", timezone: "Asia/Seoul");',
        f'set_field("axgate_{dest}", d);'])

for number,name in [('1','icmp'),('2','igmp'),('6','tcp'),('17','udp'),('47','gre'),('50','esp'),('51','ah'),('58','icmpv6')]:
    rule('axgate_3_protocol_'+number,3,'has_field("axgate_proto") AND to_string($message.axgate_proto) == '+q(number),[
        'set_field("axgate_transport", '+q(name)+');'])

for action,outcome in [('pass','allow'),('drop','deny')]:
    rule('axgate_3_action_'+action,3,'has_field("axgate_action") AND to_string($message.axgate_action) == '+q(action),[
        'set_field("axgate_policy_action", '+q(outcome)+');'])

for oper,kind in [('open','session_open'),('close','session_close')]:
    rule('axgate_3_type_'+oper,3,'has_field("axgate_oper") AND to_string($message.axgate_oper) == '+q(oper),[
        'set_field("axgate_log_type", '+q(kind)+');'])
rule('axgate_3_type_drop',3,'has_field("axgate_action") AND to_string($message.axgate_action) == "drop" AND to_string($message.axgate_oper) != "open" AND to_string($message.axgate_oper) != "close"',[
    'set_field("axgate_log_type", "traffic_deny");'])

families={'user_auth':['ver','time','type','username','host','action'],
          'admin_audit':['ver','time','sev','type','user','vd_id','host','action'],
          'vpn_tunnel':['ver','stime','etime','proto','local_addr','remote_addr','prof_id','vd_id','detail']}
for kind,keys in families.items():
    condition=' AND '.join('has_field("axgate_'+k+'")' for k in keys)
    rule('axgate_3_type_'+kind,3,condition,['set_field("axgate_log_type", '+q(kind)+');'])
    rule('axgate_4_parsed_'+kind,4,condition,['set_field("axgate_parse_status", "parsed");'])
for program,kind in [('dhcpd','dhcp'),('IMI','imi')]:
    rule('axgate_3_type_'+kind,3,'has_field("axgate_msg") AND has_field("axgate_program") AND to_string($message.axgate_program) == '+q(program),[
        'set_field("axgate_log_type", '+q(kind)+');'])
rule('axgate_3_type_system_unknown',3,'has_field("axgate_msg") AND to_string($message.axgate_program) != "dhcpd" AND to_string($message.axgate_program) != "IMI"',[
    'set_field("axgate_log_type", "system_message");'])
rule('axgate_4_parsed_msg',4,'has_field("axgate_ver") AND has_field("axgate_msg")',['set_field("axgate_parse_status", "parsed");'])

for action in ['login','logout','authentication','update','execute','change otp key','change password']:
    rule('axgate_3_event_'+action.replace(' ','_'),3,'has_field("axgate_action") AND starts_with(to_string($message.axgate_action), '+q(action+':')+')',[
        'set_field("axgate_event_action", '+q(action.replace(' ','_'))+');'])
family_pattern=r'^([^:]+)(?::|$)'
rule('axgate_3_event_family',3,'has_field("axgate_action") AND regex('+q(family_pattern)+', to_string($message.axgate_action)).matches',[
    'let r = regex('+q(family_pattern)+', to_string($message.axgate_action), ["family"]);',
    'set_field("axgate_event_family", regex_replace("^\\\\s+|\\\\s+$", to_string(r["family"]), ""));'])
for outcome,p in [('failure',r'\bfail(?:ure)?\b'),('success',r'\bsuccess\b')]:
    rule('axgate_3_auth_'+outcome,3,'has_field("axgate_action") AND (has_field("axgate_username") OR has_field("axgate_user")) AND NOT starts_with(to_string($message.axgate_action), "execute:") AND regex('+q(p)+', to_string($message.axgate_action)).matches',[
        'set_field("axgate_auth_outcome", '+q(outcome)+');'])
client_pattern=r'\(os: (.*?) / real-mac: (.*?) / device-id: ([^)]+)\)'
rule('axgate_3_client_metadata',3,'has_field("axgate_username") AND has_field("axgate_action") AND regex('+q(client_pattern)+', to_string($message.axgate_action)).matches',[
    'let r = regex('+q(client_pattern)+', to_string($message.axgate_action), ["os", "mac", "device_id"]);',
    'set_field("axgate_client_os", to_string(r["os"]));',
    'set_field("axgate_client_real_mac", to_string(r["mac"]));',
    'set_field("axgate_client_device_id", to_string(r["device_id"]));'])
peer_pattern=r'(?:^|;\s*)peer=([^;]+);\s*HN=([^;]+)'
rule('axgate_3_vpn_peer',3,'has_field("axgate_local_addr") AND has_field("axgate_detail") AND regex('+q(peer_pattern)+', to_string($message.axgate_detail)).matches',[
    'let r = regex('+q(peer_pattern)+', to_string($message.axgate_detail), ["peer", "hn"]);',
    'set_field("axgate_vpn_peer", to_string(r["peer"]));',
    'set_field("axgate_vpn_hn", to_string(r["hn"]));'])

geoip_pattern = r'^Geoip\s*:\s*([^/]+)/(.+)$'
rule('axgate_3_geoip_detail',3,'has_field("axgate_detail") AND regex('+q(geoip_pattern)+', to_string($message.axgate_detail)).matches',[
    'let r = regex('+q(geoip_pattern)+', to_string($message.axgate_detail), ["geoip_continent", "geoip_country_name"]);',
    'set_field("axgate_geoip_continent", to_string(r["geoip_continent"]));',
    'set_field("axgate_geoip_country_name", to_string(r["geoip_country_name"]));',
    'set_field("axgate_reason_type", "geoip_description");'])
rule('axgate_3_session_denied_detail',3,'has_field("axgate_detail") AND starts_with(to_string($message.axgate_detail), "Session denied")',[
    'set_field("axgate_reason_type", "session_denied");'])
interface_pattern = r'\(in:([^\[]+)\[([^\]]+)\]->out:([^\[]+)\[([^\]]+)\]\)'
rule('axgate_3_detail_interfaces',3,'has_field("axgate_detail") AND regex('+q(interface_pattern)+', to_string($message.axgate_detail)).matches',[
    'let r = regex('+q(interface_pattern)+', to_string($message.axgate_detail), ["ingress_interface", "detail_source_zone", "egress_interface", "detail_destination_zone"]);',
    'set_field("axgate_ingress_interface", to_string(r["ingress_interface"]));',
    'set_field("axgate_detail_source_zone", to_string(r["detail_source_zone"]));',
    'set_field("axgate_egress_interface", to_string(r["egress_interface"]));',
    'set_field("axgate_detail_destination_zone", to_string(r["detail_destination_zone"]));'])

rule('axgate_41_parsed',4,'has_field("axgate_ver") AND has_field("axgate_stime") AND has_field("axgate_device") AND has_field("axgate_src") AND has_field("axgate_dst") AND has_field("axgate_action") AND has_field("axgate_oper") AND has_field("axgate_detail")',[
    'set_field("axgate_parse_status", "parsed");'])
rule('axgate_42_bytes',4,'has_field("axgate_sent_bytes") AND has_field("axgate_received_bytes")',[
    'set_field("axgate_total_bytes", to_long($message.axgate_sent_bytes) + to_long($message.axgate_received_bytes));'])

rule('axgate_51_cleanup',5,'has_field("axgate_record")',['remove_single_field("axgate_record");'])

from canonical_fields import FIELDS, DUPLICATES
rule('axgate_60_canonical_fields',6,'has_field("axgate_parse_status")',[
    'rename_fields(fields: {'+', '.join('axgate_'+k+': '+q(v) for k,v in FIELDS.items())+'});'])
rule('axgate_70_continue',7,'has_field("axgate_parse_status")',['set_field("axgate_parser_version", "1.4");'])
for old,new in DUPLICATES.items():
    rule('axgate_7_duplicate_'+old,7,'has_field("'+new+'")',['remove_single_field("axgate_'+old+'");'])
for zone,detail in [('srczone','detail_srczone'),('dstzone','detail_dstzone')]:
    rule('axgate_7_duplicate_'+detail,7,'has_field("'+zone+'") AND has_field("'+detail+'") AND to_string($message.'+zone+') == to_string($message.'+detail+')',['remove_single_field("'+detail+'");'])
rule('axgate_7_action_text',7,'has_field("axgate_detail_kind") AND to_string($message.axgate_detail_kind) == "action" AND to_string($message.action) == to_string($message.msg)',['remove_single_field("action");'])
rule('axgate_80_remove_duplicates',8,'has_field("axgate_parse_status") AND to_string($message.axgate_parse_status) == "parsed"',[
    'remove_multiple_fields(names: ["axgate_detail_kind", "axgate_policy_action"]);'])
(OUT / 'all_rules.txt').write_text('\n'.join(sources),encoding='utf-8')
pipeline = 'pipeline "AXGATE syslog parser"\n' + '\n'.join(
    f'stage {i} match either\n' + '\n'.join(f'  rule "{name}";' for name in names) for i,names in stages.items())+'\nend\n'
(OUT / 'pipeline.txt').write_text(pipeline,encoding='utf-8')
(OUT / 'rule_manifest.json').write_text(json.dumps([{'title':s.split('"')[1], 'source':s} for s in sources],ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Generated {len(sources)} rules in {OUT}')
