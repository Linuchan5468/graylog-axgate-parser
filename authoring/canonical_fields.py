FIELDS = {
 'source_ip':'srcip','destination_ip':'dstip','source_port':'srcport','destination_port':'dstport',
 'source_nat_ip':'srcnatip','destination_nat_ip':'dstnatip','source_nat_port':'srcnatport','destination_nat_port':'dstnatport',
 'sent_bytes':'sentbyte','received_bytes':'rcvdbyte','sent_packets':'sentpkt','received_packets':'rcvdpkt',
 'total_bytes':'totalbyte','ip_protocol_number':'proto','transport':'ipproto',
 'sess_id':'sessionid','p_sess_id':'parent_sessionid','rule_id':'policyid','rule_priority':'policypriority',
 'rule_ver':'policyver','security_level':'securitylevel','nat_type':'nattype','vd_id':'vdid',
 'session_start':'starttime','session_end':'endtime','event_time':'eventtime',
 'f_zone':'srczone','t_zone':'dstzone','ingress_interface':'srcintf','egress_interface':'dstintf',
 'detail_source_zone':'detail_srczone','detail_destination_zone':'detail_dstzone',
 'vendor':'vendor','device':'devname','program':'app','log_type':'logtype','detail':'msg',
 'action':'action','event_action':'eventaction','event_family':'eventfamily','auth_outcome':'authresult',
 'uid':'userid','username':'user','user':'adminuser','realname':'realname','group':'usergroup',
 'client_ip':'clientip','client_os':'clientos','client_real_mac':'clientmac','client_device_id':'clientdeviceid',
 'connect_reason':'connectreason','type':'logchannel','sev':'severity','mac':'usermac','expire':'expire','country':'country','ver':'logver','oper':'sessionop',
 'tunnel_local_ip':'localip','tunnel_remote_ip':'remoteip','vpn_peer':'peerip','vpn_hn':'peeruser','prof_id':'profileid',
 'geoip_continent':'geoipcontinent','geoip_country_name':'geoipcountry','reason_type':'reason',
 'snat_id':'snatid','dnat_id':'dnatid','ipsec_id':'ipsecid','ips_id':'ipsid','addos_id':'ddosid',
 'l7_id':'l7id','ts_id':'tsid','svc_id':'svcid','av_id':'avid','as_id':'asid',
}
DUPLICATES = {'src':'srcip','dst':'dstip','nat_src':'srcnatip','nat_dst':'dstnatip',
 'sport':'srcport','dport':'dstport','nat_sport':'srcnatport','nat_dport':'dstnatport',
 's_bytes':'sentbyte','r_bytes':'rcvdbyte','s_pkts':'sentpkt','r_pkts':'rcvdpkt','proto':'proto',
 'rule_pri':'policypriority','security_lvl':'securitylevel','stime':'starttime','etime':'endtime','time':'eventtime',
 'host':'clientip','local_addr':'localip','remote_addr':'remoteip','msg':'msg'}

def canonicalize(fields):
    out=dict(fields)
    for old,new in FIELDS.items():
        key='axgate_'+old
        if key in out:
            out[new]=out.pop(key)
    for field,detail in [('srczone','detail_srczone'),('dstzone','detail_dstzone')]:
        if detail in out and out.get(field)==out[detail]: out.pop(detail)
    if fields.get('axgate_detail_kind')=='action':
        out.pop('action',None) # same free text is already in msg
    for old,new in DUPLICATES.items():
        if new in out: out.pop('axgate_'+old,None)
    for field in ['axgate_detail_kind','axgate_policy_action']:
        if out.get('axgate_parse_status')=='parsed':out.pop(field,None)
    return out
