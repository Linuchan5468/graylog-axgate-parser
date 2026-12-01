# 설치·검증·원복

1. 기존 Pipeline/규칙/Stream 연결과 Processor 설정을 백업합니다.
2. releases/axgate-content-pack-r6.json을 System > Content Packs에서 Upload/Install합니다.
3. 서버 컴파일 오류 확인 후 src/pipeline.txt와 설치 Pipeline을 대조합니다.
4. 해당 장비 전용 Stream에서 이전 parser 연결을 해제하고 신규 Pipeline 하나만 연결합니다. Input/Stream/Index Set/매핑은 자동 생성·변경하지 않습니다.
5. Stream 판정에 필요한 Message Filter Chain / Stream Rule Processor가 Pipeline보다 먼저 실행되게 합니다. 다른 Pipeline 의존성도 점검합니다.
6. 신규 실제 Input 메시지로 유형별 정상/부분/미지원, 필드 값/타입, 원문 보존, processing/indexing errors를 확인합니다. Simulator는 별도 Resolver 실행 검증을 대체하지 않습니다.
7. 원복은 신규 연결 해제 후 기존 Pipeline 재연결입니다. 기존 Pack을 먼저 Uninstall하지 마십시오.

IP 필드는 유효성 검사 후 String으로 저장하므로 GeoIP Resolver를 Pipeline 뒤에 둡니다. ip 인덱스 매핑 유지 가능. 후속 IP 객체 의존 함수는 별도 검토. probe 없이 최종 검증하고 서버 3대에서 반복합니다. 기존 저장 메시지는 소급 변경되지 않습니다.
