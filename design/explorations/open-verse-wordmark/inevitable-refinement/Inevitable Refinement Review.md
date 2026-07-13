# VERSE Inevitable Refinement Review

**Status:** Exploratory / Single lead proof / No adoption

**Candidate:** `OVW-F01-06` only

**Date:** 2026-07-13

**Scope:** Form, spacing, weight, optical balance, terminals, curves, visible bounds, and environment evidence

## 結論

`OVW-F01-06`を、探索用primitiveを調整したロゴから、意図を持つ一つのワードマークへ引き上げた。

新しい案は作っていない。F03、F05、独立symbol、モノグラム、色、gradient、effectは追加していない。変更したのは、同じFinal-E Next Armの輪郭品質と運用精度だけである。

今回のproofは、前回より明確に強い。ただし、完成・正式採用・商標clearance・実素材検証を意味しない。ブランドの格を一段上げるという今回の目的に対する、次の単一lead proofである。

## 何が未仕上げだったか

現行Stress Test proofの問題は、最終Eのideaではなく、周囲の文字がそのideaを支えられる精度に達していなかったことにある。

| 要素 | 旧proof | 今回の補正 |
| --- | --- | --- |
| V | 2 polygonが同じbottom pointsへ収束し、`24.5u`幅の平底 | 単一contour。baseline `+2u` overshootと`2u` micro-flat |
| E | 垂直・水平とも`24.5u`、上下完全対称 | 垂直`24u`、水平`22u`。top `110`、middle `84`、bottom `112` |
| 最終E | middle arm `127.12u`。理由を説明しにくい端数 | middle arm `126u`。冒頭Vの幅`126u`と一致 |
| R | 2つのcurveが中央でcuspを作り、右側がpeanut状 | 右端で垂直接線が連続する一つのbowl。leg joinも再描画 |
| S | upper-left / lower-rightで接線が折れ、miterが折れを強調 | F01の比率を保持し、2箇所をtangent-continuousに補正 |
| Pair gaps | `25 / 27 / 27 / 27` | `22 / 25 / 22 / 24`。斜線・曲線・stemの白場を光学的に均衡 |
| Weight | 全字`24.5u` | 垂直、水平、斜線、bowl、leg、curveを個別補正 |
| Master bounds | `1000 × 240`に約28%の内蔵左右余白 | visible ink `707u`を`709 × 166`へtrim。clear spaceは外部規則化 |
| Polarity | 正位置と反転が同一geometry | reversedは白の膨張を抑える別optical master |

## 造形判断

### V — 始まりの緊張

Vは語頭で、全体の重力を決める。現行の大きな平底は、安定ではなく未処理に見えた。

新しいVは、幅`126`、cap height`160`を維持しながら、内側頂点をbaselineより上へ戻し、外側だけ`2u`overshootさせた。底のmicro-flatは2単位である。数学的な一点では加工時に壊れ、大きな平底では鈍くなる。その間にある、視覚上は点に見え、productionでは輪郭を保てる最小値を選んだ。

### E — 規則を見せる文字

最初のEは、最後のEが破る規則を先に示す。

垂直strokeを`24u`、水平strokeを`22u`とし、同じ数値より同じ濃さを優先した。top armは`110u`、bottom armは`112u`。bottomを僅かに長くすることでbaseline側を安定させ、middleは視覚中心へ1単位上げた。

### R — 黒溜まりをなくす

旧Rはbowl中央で接線が反転し、上下2つの膨らみが接続したように見えた。今回のbowlは、右端で垂直接線が連続する一つのcurveである。

legは別の記号として付けず、bowl下部から自然に荷重を受ける。大判でcuspが出ず、小サイズや反転でもcounterが閉じないことを優先した。実素材用ink trapは、印刷・刻印・刺繍の実測後にproduction correctionとして判断する。

### S — 曲線に人の判断を残す

Sは唯一の連続curveであり、機械的なEとRの間に時間を作る。新しいsymbolic detailは足さず、旧F01の上下massとterminal位置を維持した。

変更したのは、upper-leftとlower-rightのcontrol alignmentである。曲線の進行方向を1本に揃え、拡大時の折れを消した。terminalはflat cutのままにし、丸端やchamferで親しみを演出していない。

### Spacing — 数値ではなく白場を揃える

同じ数値のtrackingは、Vの斜線、Rのleg、Sのcurve、Eのstemの後では同じ余白に見えない。

- V–E: `22u`
- E–R: `25u`
- R–S: `22u`
- S–E: `24u`

R–Sを詰めたのは、R legとS upper bowlが作る外向きの白場を抑えるためである。E–Rを広くしたのは、直線stem同士の密度を解放するためである。

## 正位置と反転

silhouette、glyph widths、pair gaps、最終Eの意味は同一である。一方、暗背景の白い形は同じ寸法でも太く見える。

そのため、reversed masterはvertical、horizontal、bowl、leg、S curveを約3%細くした。これは別案ではなく、同じ形を同じ濃さに見せるためのoptical executionである。

## Visible boundsとclear space

探索用の`1000 × 240` viewBoxは比較boardには有効だったが、production masterとしては左右の透明余白が大きく、表示幅と実際のink幅を混同させた。

今回のmasterは、visible ink `707u`を`709 × 166`へtrimした。clear spaceはファイルに埋め込まず、用途側で次を守る。

- Standard minimum: `0.5H = 80u`
- Compact exception: `0.25H = 40u`
- Hero / presentation: `0.75H–1H`を推奨

trackingを縮めて余白不足を解決しない。

## Environment verdict

判定は`Pass candidate / Conditional / Format fail / Unverified`を区別する。SVG mockupは実機・実素材のPass証拠ではない。

| Environment | Verdict | Evidence and condition |
| --- | --- | --- |
| GitHub | Conditional | Repository / organization headerは`96px+`でPass候補。avatarはFormat fail |
| X | Conditional | Cover / headerはPass候補。timeline avatarはFormat fail |
| Web Header | Pass candidate | Mobile `96px+`、desktop `128px+`、clear space `0.5H` |
| Favicon | Format fail | `16–32px`のfull wordmarkへ圧縮・crop・V/E切り出しをしない |
| MacBook | Pass candidate | Header `128–160px`、positive / reversedを背景で使い分ける |
| iPhone | Conditional | Mobile web `96–112px`はPass候補。app iconはFormat fail |
| Business card | Pass candidate / Unverified | `32mm`を基準。coated / uncoatedの実刷りが必要 |
| Presentation | Pass candidate | Cover `256–300px`、corner / footerは`128px`を推奨 |
| Aluminum engraving | Unverified | `25 / 35 / 50mm`を実加工。`35mm`を暫定gate |
| Embroidery | Unverified | `50 / 65 / 80mm`を実縫製。`65mm`を暫定gate |
| Signage | Pass candidate / Unverified | `0.5 / 1 / 2m`、角度・昼夜・視距離を実環境確認 |

## Size policy

サイズは透明なviewBoxではなく、実際のvisible ink widthで測る。

| Visible width | Cap height | Positive vertical | E protrusion | Status |
| ---: | ---: | ---: | ---: | --- |
| 16px | 3.62px | 0.54px | 0.32px | Identity fail |
| 24px | 5.43px | 0.81px | 0.48px | Identity fail |
| 32px | 7.24px | 1.09px | 0.63px | Identity fail |
| 48px | 10.86px | 1.63px | 0.95px | Degraded |
| 64px | 14.48px | 2.17px | 1.27px | Controlled exception minimum |
| 96px | 21.73px | 3.26px | 1.90px | Preferred minimum |
| 128px | 28.97px | 4.35px | 2.53px | Primary digital use |
| 256px | 57.93px | 8.69px | 5.07px | Presentation / large use |

## なぜこの形しかあり得なかったのか

VERSEは、名前の外に意味を足す必要がない。`Verse`という言葉は、一節であり、その後に次の一節があることをすでに含んでいる。

だから変化は、読字順の最後でだけ起きる。

- Vで変えれば、意味より語頭の記号が先に立つ。
- Rで変えれば、接続や分岐のsymbolに見える。
- Sで変えれば、movementそのものが主役になる。
- 独立symbolを足せば、VERSEという名前の外から説明を持ち込むことになる。

最後のEなら、文字として読み終えた地点に、次へ続く余白を残せる。

伸ばすのはmiddle armである。

- top armでは屋根やoverlineになる。
- bottom armではunderlineや速度線になる。
- 斜めにすればarrowになる。
- middle armだけが、Eの読字を壊さず、行き先を断定せず、ただ続きを残せる。

そのarm全長は`126u`。冒頭Vの幅も`126u`である。始まりの幅が、最後の一画としてもう一度現れる。語は閉じるが、比例は次へ続く。

四文字の規律が信頼を作り、一つだけの逸脱が記憶を作る。他には何も足さない。

> VERSEという語を最初に正確に読ませ、最後のEの一画だけを次へ残す。それが、意味を増やさずに意味を可視化できる最小の差だった。

## 外部benchmarkから採用した規律

形は模倣していない。公式一次資料から採用したのは、長期運用の規律である。全資料は2026-07-13に確認した。

- Apple: 提供master、固定比率、positive / reverse、数値化したclear spaceとminimum size。[Marketing Resources and Identity Guidelines](https://developer.apple.com/app-store/marketing/guidelines/)
- Stripe: wordmarkの承認色を絞り、背景別masterを使い、assetを改変しない。[Stripe Newsroom — Information and assets](https://stripe.com/jp/newsroom/information)
- IBM: 1972年以来の基本形、一貫使用、正位置と反転で異なるoptical correction、字間改変禁止。[IBM Design Language — 8-Bar](https://www.ibm.com/design/language/ibm-logos/8-bar/)
- Linear: spaceがある限りwordmarkを優先し、tight square surfaceは別assetの仕事として分ける。[Linear Brand Guidelines](https://linear.app/brand)
- Notion: wordmarkとsquare markを別の主要資産として管理し、混同を招くlook & feelの模倣を禁じる。[Notion Trademark Usage Guidelines](https://www.notion.so/Notion-Trademark-Usage-Guidelines-9826313c686a4f6e9d8a48347162714b)
- OpenAI: wordmarkを主要資産とし、balance / proportion / clear spaceを固定し、unapproved variationやeffectを使わない。[OpenAI Design Guidelines](https://openai.com/brand/)

Apple、Stripe、Linear、Notionの公開資料は、企業ロゴ内部の非公開gridやcurve構築を説明していない。存在しない黄金比や競合由来の造形物語は作らない。

## Adoption前に残るgate

1. 10名以上の第三者による1秒読字、競合誤認、5分後再認テスト
2. 日本・米国を含む文字商標・図形商標・類似ロゴの専門調査
3. 32mm名刺のcoated / uncoated実刷り
4. 35mm anodized aluminumの複数加工設定
5. 50 / 65 / 80mm刺繍のtwill / knit実縫製
6. 0.5 / 1 / 2m看板の角度・昼夜・距離テスト
7. 主要OS / browser / DPR 1–3での96 / 128px実ラスタ確認
8. 正位置 / 反転の最終outline化とproduction master管理
9. 新しい会社Purposeと、最終Eへ付与する意味のFounder approval

## Final decision

**No adoption. No finished logo. One refined lead proof.**

`OVW-F01-06`以外を増やさない。今回の形を実環境と第三者の証拠へ進め、証拠が不足する箇所だけをさらに磨く。
