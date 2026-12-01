# AXGATE 분석 및 파싱 설계

## 입력
Graylog에서 내보낸 timestamp와 message를 입력으로 사용했습니다. 이 형식에는 원래 syslog 패킷의 PRI, 헤더 및 전송 프레이밍 정보가 없습니다.

## 파싱 전략
트래픽/VPN은 첫 ,message:, 인증/감사는 첫 ,action:, 프로세스 상태는 첫 ,msg:에서 header와 자유문을 분리합니다. header만 key_value로 해석하여 본문의 쉼표·콜론·키처럼 보이는 문자열을 보존합니다. connect-reason 키는 정규화합니다.
stage 0 초기화, 1 record/program 탐색, 2 추출, 3 타입/분류/상세 해석, 4 상태 및 합산, 5 임시 record 정리, 6 공통 필드 rename, 7 확인된 원본 중복 정리, 8 보조 필드 정리. 선택 규칙에는 continuation을 둡니다.
NAT 주소 0.0.0.0과 포트 0, ID의 0 및 leading zero를 보존합니다. 필드 존재만으로 NAT/보안 기능 활성화를 추론하지 않습니다. 원본 zone과 상세 zone이 다르면 둘 다 유지합니다. 미래 미지 필드도 남깁니다.
인증 결과는 action 맥락으로 분류하며 execute 명령의 success/failure를 인증 성공으로 오인하지 않습니다. DHCP/IMI는 프로그램 증거가 없으면 system_message로 남깁니다. message/source/timestamp/full_message는 변경하지 않습니다. stime은 세션 시작이므로 수신 timestamp를 덮어쓰지 않습니다.

## 검증과 리비전
기반 r5/parser1.4는 105개 규칙과 9개 stage로 구성됩니다. 로컬 필드 보존 검사에서 비교한 필드 값이 일치했습니다.
현재 r6는 IP 저장 표현식 9개 문자열화. 원본 유효성 검사와 NAT zero 보존은 유지합니다. 과거 7.1.9 grammar 검사/로컬 필드 검증과 r6 서버 런타임 검증은 별개입니다. grammar_validation_r3.json의 파일명은 역사적 이름이며 내용의 규칙 수/범위를 참고하십시오.
