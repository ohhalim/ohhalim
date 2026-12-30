<details name="lang">
<summary><b>🇰🇷 한국어로 보기 (Korean)</b></summary><br>

> 1. 확인할 수 없는 말로 우기거나 나를 속이고 싶지 않다.
> 2. 만들어서 결과를 보고, 틀렸으면 인정하고 고치고 싶다.
> 3. 그게 직업만이 아니라 사는 방식이면 좋겠다.

지금은 [재즈 즉흥연주 파트너](https://github.com/ohhalim/realtime-jazz-partner)([🤗 허깅페이스 모델](https://huggingface.co/ohhalim/realtime-jazz-partner))와 [MembershipFlow](https://membershipflow.site)를 만들고 있습니다.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-ko-dark.svg"><img align="left" width="410" src="assets/stats-ko-light.svg" alt="ohhalim의 GitHub 통계: 커밋 언어, 기여 달력, 연속 기여"></picture>
<a href="https://github.com/ohhalim/realtime-jazz-partner"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/improv-ko-dark.svg"><img width="410" src="assets/improv-ko-light.svg" alt="재즈 즉흥연주 파트너: 왼손으로 코드를 치면 AI가 오른손 솔로를 실시간으로 이어서 연주합니다."></picture></a>
<a href="https://github.com/ohhalim/MembershipFlow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/membershipflow-ko-dark.svg"><img width="410" src="assets/membershipflow-ko-light.svg" alt="MembershipFlow: 골프 회원권 거래소 6곳의 시세를 매일 모아 차트로 보여주고, 목표가에 닿으면 알립니다."></picture></a>
<br clear="all">

### 재즈 즉흥연주, 여기까지 온 과정

2025년 11월부터 혼자 만들고 있습니다. 커밋 2,900여 개, 실험 문서 168편, 테스트 파일 140개가 쌓였습니다.

1. **직접 학습.** 1,340만 파라미터 Music Transformer를 학습하고 연주자별 LoRA를 붙였습니다. 연주자 차이가 귀에 들리는지는 확인하지 못했습니다.
2. **모델 교체.** 2026년 10월 Aria로 바꾸고, 맥에서 실시간으로 이어 연주하도록 MLX 스트리밍을 만들었습니다. 그래도 다시 쓰고 싶은 솔로는 나오지 않았습니다.
3. **양손 구분.** 12월에 왼손과 오른손을 구분해 배우는 방식으로 바꿨고, 이것이 지금의 실시간 연주가 됐습니다.

**가장 공들인 부분은 개인화입니다.** 양손 연주 녹음 약 30분을 학습해 솔로의 음 선택과 리듬을 그 사람 쪽으로 옮깁니다. 피아니스트 8명의 녹음으로 시험했을 때 음정과 음 간격이 평균 약 25% 본인에 가까워졌지만, 두 명은 거의 변하지 않았습니다. 과정과 한계는 [개인화 문서](https://github.com/ohhalim/realtime-jazz-partner/blob/HEAD/docs/PERSONALIZE.md)에 적었습니다. 모델과 내 연주를 가르치는 데 필요한 파일은 [허깅페이스](https://huggingface.co/ohhalim/realtime-jazz-partner)에 공개했습니다(애플 실리콘 맥, 비상업적 이용).

| 막힌 문제 | 고친 방법 | 결과 |
|---|---|---|
| 왼손이 바뀌면 미리 만든 솔로가 어긋남 | 아직 울리지 않은 음을 버리고 바로 다시 생성 | 반응 중앙값 47 ms, 64분 동안 28,132음 중 늦어서 버린 음 0 |
| 오래 켜 두면 메모리가 계속 늘어남 | 캐시에 1 GB 한도 지정 | 21분 만에 14 GB 초과 → 64분 뒤에도 2.2 GB |
| 이어서 치면 솔로가 점점 높은 음으로 올라감 | 음 높이를 맞춘 짝으로 다시 학습 | 4분 연주 66번 중 22번 → 0번 |

채택하지 않은 실험도 [실험 기록](https://github.com/ohhalim/realtime-jazz-partner/tree/HEAD/docs/experiments)에 남겼습니다. 위 결과는 모두 자동 측정이고, 사람이 듣고 좋다고 확인한 기록은 아직 없습니다. 다음은 제 연주를 녹음해 가르치고 직접 쳐 보며 판단하는 일입니다.

</details>
<details name="lang" open>
<summary><b>English</b></summary><br>

> 1. I don't want to insist on things I can't verify, or fool myself.
> 2. I want to build things, look at the results, and when I'm wrong, admit it and fix it.
> 3. I hope that is not just how I work, but how I live.

I'm building a [real-time jazz improvisation partner](https://github.com/ohhalim/realtime-jazz-partner) ([model on 🤗 Hugging Face](https://huggingface.co/ohhalim/realtime-jazz-partner)) and [MembershipFlow](https://membershipflow.site).

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-en-dark.svg"><img align="left" width="410" src="assets/stats-en-light.svg" alt="GitHub stats for ohhalim: commit languages, contribution calendar, streaks"></picture>
<a href="https://github.com/ohhalim/realtime-jazz-partner"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/improv-en-dark.svg"><img width="410" src="assets/improv-en-light.svg" alt="Realtime Jazz Partner: play chords with your left hand, and the AI improvises the right-hand solo in real time."></picture></a>
<a href="https://github.com/ohhalim/MembershipFlow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/membershipflow-en-dark.svg"><img width="410" src="assets/membershipflow-en-light.svg" alt="MembershipFlow: tracks golf membership prices from 6 exchanges daily and alerts you when your target is hit."></picture></a>
<br clear="all">

### Jazz improvisation: how it got here

I have been building this alone since November 2025: 2,900+ commits, 168 experiment documents and 140 test files so far.

1. **Training my own model.** I trained a 13.4M-parameter Music Transformer and added a LoRA for each pianist. I could not confirm that the difference between pianists was audible.
2. **Switching models.** In October 2026 I moved to Aria and built MLX streaming so it could keep playing in real time on a Mac. It still did not produce a solo I wanted to use again.
3. **Separating the hands.** In December I changed the training to tell the left hand from the right. That became today's real-time partner.

**Personalization is where I put the most work.** It trains on about 30 minutes of two-handed playing and moves the solo's note choice and rhythm toward that player. In tests with recordings of eight pianists, intervals and note spacing moved about 25% closer to the player on average, but two of the eight barely changed. The process and its limits are in the [personalization doc](https://github.com/ohhalim/realtime-jazz-partner/blob/HEAD/docs/PERSONALIZE.md) (in Korean). The model and the files needed to teach it your own playing are on [Hugging Face](https://huggingface.co/ohhalim/realtime-jazz-partner) (Apple Silicon Mac, non-commercial use).

| Problem | Fix | Result |
|---|---|---|
| Solo generated ahead stops fitting when the left hand changes | Drop the notes not yet played and regenerate right away | 47 ms median response; 0 of 28,132 notes dropped for being late over 64 minutes |
| Memory keeps growing in long sessions | Cap the cache at 1 GB | Over 14 GB after 21 minutes → 2.2 GB even after 64 minutes |
| Solo drifts higher and higher as you keep playing | Retrain on pitch-matched pairs | 22 of 66 four-minute runs → 0 of 66 |

Experiments I did not adopt are also kept in the [experiment log](https://github.com/ohhalim/realtime-jazz-partner/tree/HEAD/docs/experiments) (in Korean). All results above are automatic measurements; there is no record yet of a listener confirming that the solos sound good. Next, I will record my own playing, train on it, and judge the result by playing with it myself.

</details>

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
