<h2>
확인할 수 없는 말로 우기거나 나를 속이고 싶지 않다.<br>
만들어서 결과를 보고, 틀렸으면 인정하고 고치고 싶다.<br>
그게 직업만이 아니라 사는 방식이면 좋겠다.
</h2>

지금은 [재즈 즉흥연주 파트너](https://github.com/ohhalim/fine_tuning_art-tatum_midi_solo)와 [MembershipFlow](https://membershipflow.site)를 만들고 있습니다.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg"><img align="left" width="410" src="assets/stats-light.svg" alt="ohhalim의 GitHub 통계: 커밋 언어, 기여 달력, 연속 기여"></picture>
<a href="https://github.com/ohhalim/fine_tuning_art-tatum_midi_solo"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/improv-dark.svg"><img width="410" src="assets/improv-light.svg" alt="재즈 즉흥연주 파트너: 왼손으로 코드를 치면 AI가 오른손 솔로를 실시간으로 잇고, 녹음 약 30분으로 연주자의 스타일을 학습합니다."></picture></a>
<a href="https://github.com/ohhalim/MembershipFlow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/membershipflow-dark.svg"><img width="410" src="assets/membershipflow-light.svg" alt="MembershipFlow: 골프 회원권 거래소 6곳의 시세를 매일 모아 차트로 보여주고, 목표가에 닿으면 알립니다."></picture></a>
<br clear="all">

### 재즈 즉흥연주, 여기까지 온 과정

2025년 11월부터 혼자 만들고 있습니다. 커밋 2,900여 개, 실험 문서 168편, 테스트 파일 140개가 쌓였습니다.

1. **직접 학습.** 1,340만 파라미터 Music Transformer를 학습하고 연주자별 LoRA를 붙였습니다. 연주자 차이가 귀에 들리는지는 확인하지 못했습니다.
2. **모델 교체.** 2026년 10월 Aria로 바꾸고, 맥에서 실시간으로 이어 연주하도록 MLX 스트리밍을 만들었습니다. 그래도 다시 쓰고 싶은 솔로는 나오지 않았습니다.
3. **양손 구분.** 12월에 왼손과 오른손을 구분해 배우는 방식으로 바꿨고, 이것이 지금의 실시간 연주가 됐습니다.

**가장 공들인 부분은 개인화입니다.** 양손 연주 녹음 약 30분이면 솔로의 음 선택과 리듬을 그 사람 쪽으로 옮깁니다. 녹음과 학습부터 본인 확인, 실시간 채점, 모델 교체까지 하나로 이어지고, 채점을 통과한 모델만 쓰며 언제든 이전 모델로 되돌릴 수 있습니다.

피아니스트 8명의 녹음으로 시험했을 때 음정과 음 간격이 기본 모델보다 평균 약 25% 본인에 가까워졌습니다. 다만 두 명은 거의 변하지 않았고, 솔로 하나를 듣고 누구인지 알아볼 정도는 아닙니다. 자세한 과정은 [개인화 문서](https://github.com/ohhalim/fine_tuning_art-tatum_midi_solo/blob/HEAD/docs/PERSONALIZE.md)에 있습니다.

| 막힌 문제 | 고친 방법 | 결과 |
|---|---|---|
| 왼손이 바뀌면 미리 만든 솔로가 어긋남 | 아직 울리지 않은 음을 버리고 바로 다시 생성 | 반응 중앙값 47 ms, 64분 동안 28,132음 중 늦어서 버린 음 0 |
| 오래 켜 두면 메모리가 계속 늘어남 | 캐시에 1 GB 한도 지정 | 21분 만에 14 GB 초과 → 64분 뒤에도 2.2 GB |
| 이어서 치면 솔로가 점점 높은 음으로 올라감 | 음 높이를 맞춘 짝으로 다시 학습 | 4분 연주 66번 중 22번 → 0번 |
| 정말 그 사람을 배웠는지 알 수 없음 | 녹음 일부를 빼 두고 다른 피아니스트의 모델과 비교 | 본인 4명 중 3명 판별, 남을 본인으로 본 것은 12번 중 2번 |

채택하지 않은 실험도 [실험 기록](https://github.com/ohhalim/fine_tuning_art-tatum_midi_solo/tree/HEAD/docs/experiments)에 남겼습니다. 위 결과는 모두 자동 측정이고, 사람이 듣고 좋다고 확인한 기록은 아직 없습니다. 다음은 제 연주를 녹음해 가르치고 직접 쳐 보며 판단하는 일입니다.

### MembershipFlow, 혼자 만들고 운영하기

골프 회원권은 거래소마다 가격이 다릅니다. 매일 아침 거래소 6곳의 시세를 모아 최저가와 추이를 보여주고, 목표가에 닿으면 알려 줍니다. 2026년 8월부터 운영하고 있으며, 백엔드와 프론트, 인프라와 장애 대응까지 혼자 맡고 있습니다.

| 막힌 문제 | 고친 방법 | 결과 |
|---|---|---|
| 동시 50명이 홈 화면을 열면 느려짐 | 중복 계산을 없애고 캐시 적용 | p95 18초 → 1초 이하 (로컬 재현 측정) |
| 목표가 알림이 에러도 없이 한 번도 울리지 않음 | 자기 호출로 적용되지 않던 트랜잭션을 분리 | 시세 저장이 커밋된 뒤에 알림 발송 |
| 서버가 멈추면 감시 도구도 함께 멈춤 | 지표와 로그를 별도 EC2로 이전 | 서비스 서버와 따로 장애를 감시 |
| 결제 웹훅이 순서가 바뀌거나 두 번 도착 | 늦은 이벤트는 무시하고 중복은 DB 유니크 키로 차단 | Paddle 샌드박스 검증 통과, 실결제는 아직 |

[서비스](https://membershipflow.site) · [코드](https://github.com/ohhalim/MembershipFlow) · [트러블슈팅 17건](https://github.com/ohhalim/MembershipFlow/blob/HEAD/docs/TROUBLESHOOTING.md) · [측정 기록](https://github.com/ohhalim/MembershipFlow/tree/HEAD/docs/evidence)

<p>
<img src="assets/pills/python.svg" alt="Python" height="28">
<img src="assets/pills/pytorch.svg" alt="PyTorch" height="28">
<img src="assets/pills/openjdk.svg" alt="Java" height="28">
<img src="assets/pills/springboot.svg" alt="Spring Boot" height="28">
<img src="assets/pills/mysql.svg" alt="MySQL" height="28">
<img src="assets/pills/apachekafka.svg" alt="Kafka" height="28">
<img src="assets/pills/typescript.svg" alt="TypeScript" height="28">
<img src="assets/pills/nextdotjs.svg" alt="Next.js" height="28">
<img src="assets/pills/docker.svg" alt="Docker" height="28">
<img src="assets/pills/githubactions.svg" alt="GitHub Actions" height="28">
<img src="assets/pills/prometheus.svg" alt="Prometheus" height="28">
<img src="assets/pills/grafana.svg" alt="Grafana" height="28">
</p>
