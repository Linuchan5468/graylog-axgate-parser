# 필드 사전

CSV가 기준 자료입니다. 공개본에서 example/sample 값은 제외했습니다.

| field_name | group | origin | source | intermediate_field | pipeline_type | recommended_index_type | creation_condition | description | example_values | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| srcip | 주소/NAT | 원본/정규화 | src | axgate_source_ip | String (validated IP text) | ip | 해당 원본 필드가 있을 때 | 변환 전 출발지 주소 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| dstip | 주소/NAT | 원본/정규화 | dst | axgate_destination_ip | String (validated IP text) | ip | 해당 원본 필드가 있을 때 | 변환 전 목적지 주소 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| srcport | 주소/NAT | 원본/정규화 | sport | axgate_source_port | long | long | 해당 원본 필드가 있을 때 | 출발지 포트 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| dstport | 주소/NAT | 원본/정규화 | dport | axgate_destination_port | long | long | 해당 원본 필드가 있을 때 | 목적지 포트 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| srcnatip | 주소/NAT | 원본/정규화 | nat_src | axgate_source_nat_ip | String (validated IP text) | ip | 해당 원본 필드가 있을 때 | 출발지 NAT 주소; 0.0.0.0도 보존하며 NAT 적용 여부로 단정하지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| dstnatip | 주소/NAT | 원본/정규화 | nat_dst | axgate_destination_nat_ip | String (validated IP text) | ip | 해당 원본 필드가 있을 때 | 목적지 NAT 주소; 0.0.0.0도 보존하며 NAT 적용 여부로 단정하지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| srcnatport | 주소/NAT | 원본/정규화 | nat_sport | axgate_source_nat_port | long | long | 해당 원본 필드가 있을 때 | 출발지 NAT 포트. 0도 보존 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| dstnatport | 주소/NAT | 원본/정규화 | nat_dport | axgate_destination_nat_port | long | long | 해당 원본 필드가 있을 때 | 목적지 NAT 포트. 0도 보존 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| sentbyte | 세션/트래픽 | 원본/정규화 | s_bytes | axgate_sent_bytes | long | long | 해당 원본 필드가 있을 때 | 정방향 바이트 수로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| rcvdbyte | 세션/트래픽 | 원본/정규화 | r_bytes | axgate_received_bytes | long | long | 해당 원본 필드가 있을 때 | 역방향 바이트 수로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| sentpkt | 세션/트래픽 | 원본/정규화 | s_pkts | axgate_sent_packets | long | long | 해당 원본 필드가 있을 때 | 정방향 패킷 수로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| rcvdpkt | 세션/트래픽 | 원본/정규화 | r_pkts | axgate_received_packets | long | long | 해당 원본 필드가 있을 때 | 역방향 패킷 수로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| totalbyte | 트래픽 | 파생 | s_bytes + r_bytes | axgate_total_bytes | long | long | 정방향·역방향 바이트가 모두 숫자로 변환됐을 때 | sentbyte + rcvdbyte. open/close를 함께 합산하면 중복될 수 있음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| proto | 세션/트래픽 | 원본/정규화 | proto | axgate_ip_protocol_number | long | long | 해당 원본 필드가 있을 때 | IP 프로토콜 번호. 6 TCP, 17 UDP 등 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| ipproto | 프로토콜 | 파생 | action/설명 또는 파이프라인 조건 | axgate_transport | string | keyword | 번호 1/2/6/17/47/50/51/58일 때 | proto 번호의 이름. NAT 포트와 구분 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| sessionid | 세션/트래픽 | 원본/정규화 | sess_id | axgate_sess_id | string | keyword | 해당 원본 필드가 있을 때 | 세션 식별자. 장비별 범위 고려, 문자열 유지 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| parent_sessionid | 세션/트래픽 | 원본/정규화 | p_sess_id | axgate_p_sess_id | string | keyword | 해당 원본 필드가 있을 때 | 부모 세션 식별자로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| policyid | 정책/zone | 원본/정규화 | rule_id | axgate_rule_id | string | keyword | 해당 원본 필드가 있을 때 | 정책 ID |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| policypriority | 정책/zone | 원본/정규화 | rule_pri | axgate_rule_priority | long | long | 해당 원본 필드가 있을 때 | 정책 우선순위로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| policyver | 정책/zone | 원본/정규화 | rule_ver | axgate_rule_ver | string | keyword | 해당 원본 필드가 있을 때 | 정책 버전으로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| securitylevel | 정책/zone | 원본/정규화 | security_lvl | axgate_security_level | long | long | 해당 원본 필드가 있을 때 | 장비 보안 등급. syslog severity와 구분 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| nattype | 주소/NAT | 원본/정규화 | nat_type | axgate_nat_type | string | keyword | 해당 원본 필드가 있을 때 | NAT 종류의 장비 코드. p/p-s 등의 상세 의미는 제조사 확인 필요 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| vdid | 정책/zone | 원본/정규화 | vd_id | axgate_vd_id | string | keyword | 해당 원본 필드가 있을 때 | 가상 도메인 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| starttime | 시간/버전 | 원본/정규화 | stime | axgate_session_start | DateTime | date | 원본이 yyyy-MM-dd HH:mm:ss 형식이고 날짜 변환에 성공할 때 | 세션/VPN stime 시각; Asia/Seoul로 해석. 원래 timestamp는 유지 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음; 숫자(epoch ms)로 표시돼도 실제 매핑 타입은 별도 확인 |
| endtime | 시간/버전 | 원본/정규화 | etime | axgate_session_end | DateTime | date | 원본이 yyyy-MM-dd HH:mm:ss 형식이고 날짜 변환에 성공할 때 | etime 시각; Asia/Seoul로 해석. 원래 timestamp는 유지 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음; 숫자(epoch ms)로 표시돼도 실제 매핑 타입은 별도 확인 |
| eventtime | 시간/버전 | 원본/정규화 | time | axgate_event_time | DateTime | date | 원본이 yyyy-MM-dd HH:mm:ss 형식이고 날짜 변환에 성공할 때 | 인증/감사 time 시각; Asia/Seoul로 해석. 원래 timestamp는 유지 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음; 숫자(epoch ms)로 표시돼도 실제 매핑 타입은 별도 확인 |
| srczone | 정책/zone | 원본/정규화 | f_zone | axgate_f_zone | string | keyword | 해당 원본 필드가 있을 때 | 출발 zone |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| dstzone | 정책/zone | 원본/정규화 | t_zone | axgate_t_zone | string | keyword | 해당 원본 필드가 있을 때 | 목적 zone |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| srcintf | 인터페이스 | 파생 | action/설명 또는 파이프라인 조건 | axgate_ingress_interface | string | keyword | in/out 인터페이스 및 zone 패턴이 모두 있을 때 | 차단 설명의 in 인터페이스 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| dstintf | 인터페이스 | 파생 | action/설명 또는 파이프라인 조건 | axgate_egress_interface | string | keyword | in/out 인터페이스 및 zone 패턴이 모두 있을 때 | 차단 설명의 out 인터페이스 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| detail_srczone | zone | 파생 | action/설명 또는 파이프라인 조건 | axgate_detail_source_zone | string | keyword | 설명 패턴에 일치하고 원본 zone과 다르거나 원본이 없을 때 | 설명에서 추출한 출발 zone. 원본 srczone이 같으면 중복 제거 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| detail_dstzone | zone | 파생 | action/설명 또는 파이프라인 조건 | axgate_detail_destination_zone | string | keyword | 설명 패턴에 일치하고 원본 zone과 다르거나 원본이 없을 때 | 설명에서 추출한 목적 zone. 원본 dstzone은 덮어쓰지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| vendor | 장비 | 파생 | action/설명 또는 파이프라인 조건 | axgate_vendor | string | keyword | 연결된 AXGATE Stream에서 초기화 | 파이프라인이 부여하는 제조사 표시 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| devname | 사용자/장비 | 원본/정규화 | device | axgate_device | string | keyword | 해당 원본 필드가 있을 때 | 장비 이름 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| app | 장비 | 파생 | syslog 태그 | axgate_program | string | keyword | message/full_message 또는 application_name에서 추출 가능할 때 | syslog 프로그램 태그. 응용 서비스 이름을 뜻하지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| logtype | 유형 분류 | 파생 | action/설명 또는 파이프라인 조건 | axgate_log_type | string | keyword | 초기화 후 유형별 조건에 따라 갱신 | 구조와 프로그램 태그로 분류한 로그 유형. Fortigate type/subtype와 동일한 체계가 아님 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| msg | 설명 | 파생 | message/action/msg | axgate_detail | string | keyword (긴 설명은 text/keyword 정책 검토) | 지원 구조의 마지막 자유문을 추출했을 때 | 장비 message/action/msg의 마지막 자유문을 온전히 보관 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| action | 세션/트래픽 | 원본/정규화 | action | axgate_action | string | keyword | 트래픽 또는 중복 제거 조건에 해당하지 않는 action | 트래픽의 장비 정책 동작(pass/drop). 인증·감사는 동일 자유문을 msg에 남기고 action 중복 제거 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| eventaction | 행위 분류 | 파생 | action/설명 또는 파이프라인 조건 | axgate_event_action | string | keyword | 인증·감사의 action이 지원 접두사로 시작할 때 | action의 시작 부분을 정규화한 파생 필드. 인증 결과와 별개 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| eventfamily | 행위 분류 | 파생 | action/설명 또는 파이프라인 조건 | axgate_event_family | string | keyword | action이 존재하고 패턴에 일치할 때 | action의 첫 콜론 앞 문자열에서 양 끝 공백을 제거. eventaction보다 범위가 넓음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| authresult | 인증 결과 | 파생 | action/설명 또는 파이프라인 조건 | axgate_auth_outcome | string | keyword | 계정이 있고 action이 조건에 일치할 때 | 사용자/관리자 action의 success 또는 fail/failure에서 분류. execute: 명령은 제외 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| userid | 사용자/장비 | 원본/정규화 | uid | axgate_uid | string | keyword | 해당 원본 필드가 있을 때 | 사용자 식별자로 추정. - 가능, 문자열 유지; OS UID라고 단정하지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| user | 사용자 인증 | 원본/정규화 | username | axgate_username | string | keyword | 해당 원본 필드가 있을 때 | 사용자 인증 계정. 문자열 식별자 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| adminuser | 관리 감사 | 원본/정규화 | user | axgate_user | string | keyword | 해당 원본 필드가 있을 때 | 관리자 계정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| realname | 사용자 인증 | 원본/정규화 | realname | axgate_realname | string | keyword | 해당 원본 필드가 있을 때 | 사용자 이름 원문. - 가능 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| usergroup | 사용자 인증 | 원본/정규화 | group | axgate_group | string | keyword | 해당 원본 필드가 있을 때 | 사용자 그룹 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| clientip | 주소/NAT | 원본/정규화 | host | axgate_client_ip | String (validated IP text) | ip | 해당 원본 필드가 있을 때 | 인증/관리 접속 클라이언트 주소. axgate_client_ip로 정규화 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| clientos | 인증 | 파생 | action/설명 또는 파이프라인 조건 | axgate_client_os | string | keyword | username 로그의 action에 클라이언트 설명이 있을 때 | 로그인 설명의 os 값 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| clientmac | 인증 | 파생 | action/설명 또는 파이프라인 조건 | axgate_client_real_mac | string | keyword | 클라이언트 설명 패턴에 일치할 때 | 로그인 설명의 real-mac. 원본 mac→usermac과 구분 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| clientdeviceid | 인증 | 파생 | action/설명 또는 파이프라인 조건 | axgate_client_device_id | string | keyword | 클라이언트 설명 패턴에 일치할 때 | 로그인 설명의 device-id 문자열 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| connectreason | 사용자 인증 | 원본/정규화 | connect-reason | axgate_connect_reason | string | keyword | 해당 원본 필드가 있을 때 | 인증 연결 사유. axgate_connect_reason으로 키 정규화 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| logchannel | 관리 감사 | 원본/정규화 | type | axgate_type | string | keyword | 해당 원본 필드가 있을 때 | 인증 접속 유형 또는 관리자 채널. web, https(web), ssh 등 원문 유지 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| severity | 관리 감사 | 원본/정규화 | sev | axgate_sev | string | keyword | 해당 원본 필드가 있을 때 | 장비 감사 심각도 코드. INF 등. syslog PRI severity와 별도 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| usermac | 사용자 인증 | 원본/정규화 | mac | axgate_mac | string | keyword | 해당 원본 필드가 있을 때 | 장비 기록 MAC. 0000.0000.0000 미상 값 가능 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| expire | 사용자 인증 | 원본/정규화 | expire | axgate_expire | string | keyword | 해당 원본 필드가 있을 때 | 만료 관련 HH:mm:ss 값. 날짜나 초 단위라고 단정하지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| country | 사용자/장비 | 원본/정규화 | country | axgate_country | string | keyword | 해당 원본 필드가 있을 때 | 장비 국가 필드. 원문 유지. 자유문의 Geoip 설명과 별개 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| logver | 시간/버전 | 원본/정규화 | ver | axgate_ver | string | keyword | 해당 원본 필드가 있을 때 | 장비 로그 포맷 버전. syslog RFC 버전과 구분 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| sessionop | 세션/트래픽 | 원본/정규화 | oper | axgate_oper | string | keyword | 해당 원본 필드가 있을 때 | 세션 동작. open/close/- 등 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| localip | VPN 연결 | 원본/정규화 | local_addr | axgate_tunnel_local_ip | String (validated IP text) | ip | 해당 원본 필드가 있을 때 | VPN 로컬 주소 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| remoteip | VPN 연결 | 원본/정규화 | remote_addr | axgate_tunnel_remote_ip | String (validated IP text) | ip | 해당 원본 필드가 있을 때 | VPN 상대측 터널 주소 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| peerip | VPN | 파생 | action/설명 또는 파이프라인 조건 | axgate_vpn_peer | string | keyword | local_addr가 있고 peer/HN 설명 패턴에 일치할 때 | VPN 설명의 peer 값. 문자열로 추출하며 IP 변환은 하지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음; pipeline은 문자열이므로 IP 매핑 시 별도 검증 필요 |
| peeruser | VPN | 파생 | action/설명 또는 파이프라인 조건 | axgate_vpn_hn | string | keyword | peer/HN 설명 패턴에 일치할 때 | VPN 설명의 HN 값. 의미는 장비 확인 필요 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| profileid | VPN 연결 | 원본/정규화 | prof_id | axgate_prof_id | string | keyword | 해당 원본 필드가 있을 때 | VPN 프로파일 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| geoipcontinent | Geoip | 파생 | action/설명 또는 파이프라인 조건 | axgate_geoip_continent | string | keyword | Geoip : 대륙/국가 형태일 때 | Geoip 자유문에 기록된 대륙 이름 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| geoipcountry | Geoip | 파생 | action/설명 또는 파이프라인 조건 | axgate_geoip_country_name | string | keyword | Geoip 설명 패턴에 일치할 때 | Geoip 설명의 국가 이름. 원본 country와 구분 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| reason | 설명 분류 | 파생 | action/설명 또는 파이프라인 조건 | axgate_reason_type | string | keyword | 해당 설명 패턴일 때 | 설명에서 분류한 사유 유형. 실제 차단 정책 원인을 확정하지 않음 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| snatid | 주소/NAT | 원본/정규화 | snat_id | axgate_snat_id | string | keyword | 해당 원본 필드가 있을 때 | SNAT 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| dnatid | 주소/NAT | 원본/정규화 | dnat_id | axgate_dnat_id | string | keyword | 해당 원본 필드가 있을 때 | DNAT 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| ipsecid | 보안 기능 참조 | 원본/정규화 | ipsec_id | axgate_ipsec_id | string | keyword | 해당 원본 필드가 있을 때 | IPsec 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| ipsid | 보안 기능 참조 | 원본/정규화 | ips_id | axgate_ips_id | string | keyword | 해당 원본 필드가 있을 때 | IPS 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| ddosid | 보안 기능 참조 | 원본/정규화 | addos_id | axgate_addos_id | string | keyword | 해당 원본 필드가 있을 때 | Anti-DDoS 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| l7id | 보안 기능 참조 | 원본/정규화 | l7_id | axgate_l7_id | string | keyword | 해당 원본 필드가 있을 때 | L7 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| tsid | 보안 기능 참조 | 원본/정규화 | ts_id | axgate_ts_id | string | keyword | 해당 원본 필드가 있을 때 | 장비 참조 ID. 정확한 의미는 제조사 확인 필요 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| svcid | 보안 기능 참조 | 원본/정규화 | svc_id | axgate_svc_id | string | keyword | 해당 원본 필드가 있을 때 | 서비스 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| avid | 보안 기능 참조 | 원본/정규화 | av_id | axgate_av_id | string | keyword | 해당 원본 필드가 있을 때 | Anti-Virus 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| asid | 보안 기능 참조 | 원본/정규화 | as_id | axgate_as_id | string | keyword | 해당 원본 필드가 있을 때 | Anti-Spam 참조 ID로 추정 |  | 추천 매핑이며 Content Pack은 인덱스 매핑을 강제하지 않음 |
| axgate_parser_version | 파서 상태 | 파생 | 파이프라인 | axgate_parser_version | string | keyword | 초기화 후 처리 결과에 따라 갱신 | 파서 구현 버전 |  | Content Pack revision 5 기준 |
| axgate_parse_status | 파서 상태 | 파생 | 파이프라인 | axgate_parse_status | string | keyword | 초기화 후 처리 결과에 따라 갱신 | 필수 구조 인식 상태. 모든 값의 검증/인덱싱 성공을 의미하지 않음 |  | Content Pack revision 5 기준 |
| axgate_detail_kind | 진단 중간 필드 | 파생 | 파이프라인 조건 | axgate_detail_kind | string | keyword | 완전히 parsed로 처리되지 않아 마지막 정리 단계에서 제거하지 못한 경우 | 마지막 자유문의 원본 키 구분 |  | 정상 parsed 메시지에서는 제거되는 중간 필드 |
| axgate_policy_action | 진단 중간 필드 | 파생 | 파이프라인 조건 | axgate_policy_action | string | keyword | 완전히 parsed로 처리되지 않아 마지막 정리 단계에서 제거하지 못한 경우 | 정책 동작에서 분류한 allow/deny |  | 정상 parsed 메시지에서는 제거되는 중간 필드 |
| axgate_src | 원본 보존 | 변환 실패 시 원본 | src | axgate_src | string | keyword | srcip가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_dst | 원본 보존 | 변환 실패 시 원본 | dst | axgate_dst | string | keyword | dstip가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_nat_src | 원본 보존 | 변환 실패 시 원본 | nat_src | axgate_nat_src | string | keyword | srcnatip가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_nat_dst | 원본 보존 | 변환 실패 시 원본 | nat_dst | axgate_nat_dst | string | keyword | dstnatip가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_sport | 원본 보존 | 변환 실패 시 원본 | sport | axgate_sport | string | keyword | srcport가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_dport | 원본 보존 | 변환 실패 시 원본 | dport | axgate_dport | string | keyword | dstport가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_nat_sport | 원본 보존 | 변환 실패 시 원본 | nat_sport | axgate_nat_sport | string | keyword | srcnatport가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_nat_dport | 원본 보존 | 변환 실패 시 원본 | nat_dport | axgate_nat_dport | string | keyword | dstnatport가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_s_bytes | 원본 보존 | 변환 실패 시 원본 | s_bytes | axgate_s_bytes | string | keyword | sentbyte가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_r_bytes | 원본 보존 | 변환 실패 시 원본 | r_bytes | axgate_r_bytes | string | keyword | rcvdbyte가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_s_pkts | 원본 보존 | 변환 실패 시 원본 | s_pkts | axgate_s_pkts | string | keyword | sentpkt가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_r_pkts | 원본 보존 | 변환 실패 시 원본 | r_pkts | axgate_r_pkts | string | keyword | rcvdpkt가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_proto | 원본 보존 | 변환 실패 시 원본 | proto | axgate_proto | string | keyword | proto가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_rule_pri | 원본 보존 | 변환 실패 시 원본 | rule_pri | axgate_rule_pri | string | keyword | policypriority가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_security_lvl | 원본 보존 | 변환 실패 시 원본 | security_lvl | axgate_security_lvl | string | keyword | securitylevel가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_stime | 원본 보존 | 변환 실패 시 원본 | stime | axgate_stime | string | keyword | starttime가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_etime | 원본 보존 | 변환 실패 시 원본 | etime | axgate_etime | string | keyword | endtime가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_time | 원본 보존 | 변환 실패 시 원본 | time | axgate_time | string | keyword | eventtime가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_host | 원본 보존 | 변환 실패 시 원본 | host | axgate_host | string | keyword | clientip가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_local_addr | 원본 보존 | 변환 실패 시 원본 | local_addr | axgate_local_addr | string | keyword | localip가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_remote_addr | 원본 보존 | 변환 실패 시 원본 | remote_addr | axgate_remote_addr | string | keyword | remoteip가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| axgate_msg | 원본 보존 | 변환 실패 시 원본 | msg | axgate_msg | string | keyword | msg가 생성되지 않아 중복 제거하지 못한 경우 | 원본 문자열 보존. 정규화 값이 있을 때만 제거 |  | 예: etime=- -이면 endtime이 없고 axgate_etime이 남음 |
| message | Graylog 기본 | 수신 기본 | message |  | string | text/keyword | Input/decoder 설정에 따라 존재 | Graylog message 원문. 변경하지 않음 |  | 파이프라인이 새로 만드는 필드가 아님 |
| full_message | Graylog 기본 | 수신 기본 | full_message |  | string | text/keyword | Input/decoder 설정에 따라 존재 | Store full message를 켰을 때의 syslog 헤더 포함 원문 |  | 파이프라인이 새로 만드는 필드가 아님 |
| source | Graylog 기본 | 수신 기본 | source |  | string | text/keyword | Input/decoder 설정에 따라 존재 | Syslog decoder가 정한 source. 변경하지 않음 |  | 파이프라인이 새로 만드는 필드가 아님 |
| timestamp | Graylog 기본 | 수신 기본 | timestamp |  | DateTime | date | Input/decoder 설정에 따라 존재 | Graylog 이벤트 시각. starttime으로 덮어쓰지 않음 |  | 파이프라인이 새로 만드는 필드가 아님 |
