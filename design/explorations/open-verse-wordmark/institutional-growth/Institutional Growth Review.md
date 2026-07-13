# VERSE Institutional Growth Review

**Status:** Exploratory / Same `OVW-F01-06` lead / No adoption

**Date:** 2026-07-13

**Scope:** Form, skeleton, proportion, balance, spacing, terminals, curves, whitespace, readability, polarity, industrial execution, application context, and future brand-story potential

## 結論

`OVW-F01-06`を完成させたのではない。同じ候補を、ラグジュアリーファッションとして読める表示書体から、責任を負う企業の署名へ育てた。

今回維持したものは、`VERSE`の読字、全大文字の基本骨格、単色、最終Eの中線だけが読字方向へ続く文法である。変更したものは、その文法を取り巻く緊張の置き方である。

新しい候補、独立symbol、monogram、colon、mirror、ligature、gradient、effectは追加していない。`RE:VERSE`も直接造形していない。

## なぜ現行proofがラグジュアリーに読めたか

問題は単一の線や文字ではなく、複数のカテゴリコードが同時に働いていたことにある。

- 幅`707`、cap height`160`、比率`4.419H`の横長構成
- 合計`93u`の空気を含む字間
- 視覚上ほぼ一点になる`2u`のV micro-flatとbaseline `+2u` overshoot
- 外側へ長く払うR leg
- 上下へ大きく振れ、斜めterminalを持つS
- 最終Eの`14u`突出
- 黒白、大余白、中央配置、プレゼンテーション表紙でのhero扱い

各判断は単独では高品質だった。しかし合成すると、精密さが「工学的な信頼」より「編集的な洗練」として読まれた。

加えて、前proofのSはstrokeを含む概算boundsが`y=-0.84..165.93`となり、`166u` viewBox上端で微小にclipする可能性があった。生成一致だけでは、この問題を検出できていなかった。

## 1. 今回どこを修正したか

### Form / Skeleton

文字の種類とFinal-E Next Armは変えていない。骨格を少し短く、少し重くし、gestureがV、R、S、最終Eの四箇所で競合しない状態へ戻した。

| Metric | Before | Growth | Intent |
| --- | ---: | ---: | --- |
| Visible ink | `707` | `675` | 横長の表示書体感を減らす |
| W / H | `4.419` | `4.219` | 制度的な密度を上げる |
| Glyph widths | `126/112/128/122/112` | `120/110/124/118/110` | 各字を2–5%だけ圧縮 |
| Pair gaps | `22/25/22/24` | `20/23/19/21` | editorialな空気を減らす |
| Gap total | `93` | `83` | 約10.8%圧縮 |

これはcondensed書体化ではない。`VERSE`の幅関係を維持したまま、空白と黒量の比率を運用向けへ戻した修正である。

### Weight / Optical balance

| Element | Positive before | Positive growth | Reversed growth |
| --- | ---: | ---: | ---: |
| V diagonal | `25` | `27` | `26.1` |
| E vertical | `24` | `26` | `25.1` |
| E horizontal | `22` | `24` | `23.1` |
| R bowl | `23.5` | `25.5` | `24.6` |
| R leg | `24` | `26` | `25.1` |
| S curve | `23.5` | `25.5` | `24.6` |

positiveを約6–9%重くした。数値を一律にせず、垂直、水平、斜線、曲線の見かけ重量を揃えた。reversedは各strokeを`0.9u`細くし、edgeを`0.45u`insetした。

重要な修正はEの露出terminalである。以前のreversed masterは左側だけをinsetし、最終Eの白い右端が同じ位置まで膨張していた。今回は各armの両端を`0.45u`ずつretractしている。

### V — pointからbaseへ

Vは幅`120`。inner apexを`(61, 128)`、outer baseを`x=59..63, y=164`とした。

- micro-flat: `2u → 4u`
- overshoot: baseline `+2u → +1u`
- optical center: top center`60`に対しapex center`61`

視覚上の鋭さは残るが、加工上ほぼ消える針先ではない。96pxではmicro-flatが約`0.57px`、35mm幅では約`0.21mm`になる。後者はPass値ではなく、実素材試験の対象値である。

### E — 共通datumをつくる

Eのbarは次の共通位置へ置いた。

- top: `y=3..27`
- middle: `y=70..94`
- bottom: `y=139..163`
- upper aperture: `43u`
- lower aperture: `45u`

top / middle / bottom armは`108 / 82 / 110`。bottomを2u長くし、baseline側の安定をつくる。middleの中心はcap midpointより1u上に置き、R junctionとS crossingが同じ水平帯で読めるようにした。

最終E middle armは`120u`。冒頭V幅`120u`との関係は維持した。一方、bottom armに対する突出は`14u → 10u`へ減らした。96px幅で約`1.42px`、64pxで約`0.95px`である。continuationは残るが、fashion的な横払いとして主張しすぎない境界を選んだ。

### R — kickからload-bearing legへ

R bowlはcenterlineを下げ、counter heightを`36.75u`確保した。leg joinは`y=82`から始め、基線終端を`x=96..122`へ戻した。

外へ飛び出す脚ではなく、bowlの荷重をbaselineへ受け渡す支柱として見えることを優先した。曲線から脚への接合は急な記号ではなく、一つの荷重経路として描いている。

### S — gestureを一つ減らす

SはF01の読字とmassを維持しながら、制御点を再配置した。

- upper / middle / lowerの接続方向を連続化
- 上下terminalの接線角差を約`0.049°`へ抑制
- positiveのconservative boundsを`x=4.25..118.38 / y=2.08..164.71`へ収める
- 旧proofで起こり得たviewBox上端clipを解消

S固有の流麗さをブランド記号にせず、V、R、最終Eと競合しない曲線へ戻した。

### Spacing / Whitespace

pair gapsは`20 / 23 / 19 / 21`。E–Rを最も広く、R–Sを最も狭くする関係は維持した。均一trackingではなく、斜線、stem、leg、curveがつくる白場を揃えている。

clear space minimumは`0.5H`を維持した。ラグジュアリー感を消すために保護余白そのものを削ることはしていない。修正したのは、余白を劇的な演出に使う適用文脈である。

### Readability / Size

運用方針は変えていない。

| Visible width | Cap height | Positive vertical | Final-E extension | Verdict |
| ---: | ---: | ---: | ---: | --- |
| `48px` | `11.38px` | `1.85px` | `0.71px` | Degraded |
| `64px` | `15.17px` | `2.47px` | `0.95px` | Controlled exception |
| `96px` | `22.76px` | `3.70px` | `1.42px` | Preferred |
| `128px` | `30.34px` | `4.93px` | `1.90px` | Primary |

16–32pxと正方形接点は引き続きformat failureである。太くしたことを理由に、faviconやavatarへ圧縮、crop、V切り出しを行わない。

### Brand atmosphere

ロゴを大きく中央へ置き、余白とtaglineでhero化するpresentationを評価の中心から外した。

新しいproofでは、ワードマークを左上または構造grid上の小さなidentifierとして使う。主役はdocument title、revision、date、owner、system state、material specificationである。

検証文脈はreliability report、system status、technical note、control surface、equipment plate、material scale、facility signage、document spine。すべて`Simulated / Sample / Exploratory`を明記し、実在する製品、稼働率、設備、運用実績、製造結果として見せていない。

## 2. なぜこの修正がVERSEをより信頼できるブランドにしたのか

ロゴだけで企業への信頼を獲得することはできない。信頼は、約束と実態、説明責任、運用、失敗時の対応によって蓄積される。

今回できたのは、その信頼と矛盾するカテゴリ誤読を減らすことである。

### 静けさ

静けさを「細く、広く、余白を多くすること」から切り離した。gestureを減らし、V、R、Sを規律へ戻したため、最終Eだけが意味のある例外として残る。

### 堅牢さ

線幅、V base、E aperture、R counter、S boundsを明示的なgateへ変えた。96pxと64pxで黒量が増え、明暗masterのterminal補正も実際の露出辺まで適用した。

### 信頼

ワードマークを広告の主役ではなく、責任主体の識別子として使用した。revision、status、date、owner、制約と並べることで、「何を約束し、何が未確認か」を隠さないブランド運用と整合する。

### 制度的な強さ

独自性を一つのfashionable detailへ依存させず、比率、datum、weight class、pair spacing、polarity、minimum size、material gateという再現可能な規則へ移した。人が変わり、媒体が変わっても同じ判断を再実行できる。

### Industrial Design

形を、画面上の見栄えだけでなく、加工幅へ換算できる寸法として扱った。35mm幅ではvertical約`1.35mm`、V base約`0.21mm`、Final-E extension約`0.52mm`である。

これらは製造Passではない。kerf、ink gain、thread pull、素材、塗装、視距離を実測して初めてproduction補正を確定できる。数値を示しながらPassを装わないこと自体が、Trustedという方向に必要な態度である。

## RE:VERSEの伏線

### ER / Reverse

`VERSE`には隣接する`ER`が含まれる。その順序を反転すると`RE`になる。また英単語`REVERSE`は、`RE`と`VERSE`へ分けて読むことができる。

これは将来のブランドストーリーとして強い可能性を持つ。しかし今のマスターワードマークでE–Rを強調し、反転し、結び、colonを追加すれば、まだ確定していない将来構想が現在の会社署名を支配する。

そのため今回、次を行っていない。

- E–Rのligature化
- EまたはRのmirror
- `ER → RE`の静止画表現
- colonの追加
- `RE:VERSE`のlockup
- reversalを示すarrow、loop、animation

### Continuity / Continuation

Continuityは、重要な仕組みが時間の中で途切れず、説明可能な状態を保つこと。Infrastructure企業としての信頼に関係する。

Continuationは、一つのVerseが閉じた後にも次の一節があること。最終Eの中線が担ってきた意味に関係する。

現段階で残した伏線は一つだけである。最終E middle armの全長`120u`が、冒頭V幅`120u`と一致する。終わりの一画が始まりの幅を内包するため、将来、return、revision、reversalを物語として展開できる。ただし現在の形そのものはloopやreverseを描いていない。

## 3. なぜ「デザインした」ではなく「発見した」形なのか

「発見した」は、この形が自然界に唯一存在した、という意味ではない。そのような必然性は証明できない。

ここでいう発見とは、次の制約を先に固定し、その交点まで任意性を減らしたという意味である。

1. 説明なしで`VERSE`と読める。
2. 同じ`OVW-F01-06`のFinal-E continuationだけを意味的例外として残す。
3. 大文字、単色、水平wordmarkの同一性を壊さない。
4. 96pxで読字とcontinuationが残り、64pxの例外運用を定量化できる。
5. V base、E aperture、R counter、S boundsが加工とラスタの検証対象になる。
6. positiveとreversedを別masterとして同じ濃さへ近づける。
7. luxury fashion、friendly SaaS、speed、arrow、mirror、symbolへ意味を逃がさない。
8. 将来構想を現在のロゴへ直接埋め込まない。

この制約から、幅を詰め、weightを増し、Vを加工可能にし、Rを支柱へ戻し、Sのovershootを抑え、Final-Eの突出を最小限へ静める判断が導かれた。

最後まで残った任意でない差は、最終Eの中線だけだった。

> 読字、黒量、共通datum、材料公差、明暗極性、長期運用を同時に満たす交点を探し、装飾を足すのではなく任意性を取り除いた。最後に残った唯一の例外が、VERSEという名前が本来含むcontinuationだった。

この意味で、今回は形を発明したのではなく、同じ候補の中から信頼に不要なgestureを除き、残るべき関係を発見した。

## 検証結果と残るgate

生成器は次を機械検証する。

- 出力6 SVGのexact contentとXML
- accessible title / description
- candidate IDが`OVW-F01-06`だけであること
- new candidate / symbol / direct future-brand encoding flagが`false`
- positive / reversedの別hashとstroke差
- visible bounds、E aperture、R counterとcurve continuity、S terminal angleとconservative bounds
- 96px / 64pxでのFinal-E continuation window
- SVGへ直列化した16–256px visible widthの一致
- document spine内のreversed mark containmentとsmall-text contrast
- brand / industrial context labels
- image、symbol、filter、gradient、mirror、180-degree reversalがないこと

未完了のgateは次のとおり。

1. 第三者による`VERSE`読字、luxury / infrastructureカテゴリ分類、競合誤認、5分後再認
2. 日本・米国を含む文字商標・図形商標・類似調査
3. strokeをproduction outlineへ変換したpositive / reversed最終master
4. 25 / 35 / 50mmの印刷、刻印、切削、塗装試験
5. 50 / 65 / 80mmの刺繍と生地別補正
6. 0.5 / 1 / 2m看板の距離、角度、昼夜試験
7. 48 / 64 / 96 / 128px、DPR 1–3、主要OS / browserでの実ラスタ確認
8. `RE:VERSE`の会社・製品アーキテクチャ承認後のstory検証

## Final decision

**No completion. No adoption. Same lead, deliberately cultivated.**

`OVW-F01-06`は、より信頼を示せる成長proofになった。正式な企業署名になるかは、第三者、実素材、法的調査、運用設計の証拠で判断する。
