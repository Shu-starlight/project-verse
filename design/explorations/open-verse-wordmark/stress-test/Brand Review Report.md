# VERSE Brand Review Report

**Status:** Exploratory / No selection

**Date:** 2026-07-12

**Scope:** `OVW-F01-06` / `OVW-F05-03` / `OVW-F03-04` only

## 結論

今回は正式採用しない。3案はいずれも横長ワードマークとして96px以上のデジタル環境、大判印刷、プレゼンテーション、看板で使用可能性がある。一方、16–32px、favicon、SNS avatar、iPhone / Android app iconでは3案とも成立しない。新しいシンボルを追加して失敗を隠さず、未解決のブランドシステム要件として残す。

次の検証優先順位は次のとおりとする。これは採用順位ではない。

1. **`OVW-F01-06`をlead proofとして継続する。** 最も高い信頼性、静けさ、可読性、Open continuationの直接性を示した。
2. **`OVW-F03-04`をendurance controlとして残す。** 最も静かで時代耐性がある一方、記憶点が小サイズで消える。
3. **`OVW-F05-03`をchallengerとして条件付きで残す。** 人間的な温度は明確だが、Friendly SaaSの既視感とOpenAIに近い説明原理が長期リスクになる。

デスクレビューの加重スコアは `OVW-F01-06 = 84`、`OVW-F03-04 = 74`、`OVW-F05-03 = 73`。1点差は有意な差ではなく、第三者認知テストと実素材試験なしに順位を固定しない。

## Review package

- [光学補正 Before / After](./optical-correction-sheet.svg)
- [16–1024px 視認性比較](./size-legibility.svg)
- [Digital context mockups](./digital-contexts.svg)
- [Physical context mockups](./physical-contexts.svg)
- Optical proofs: [`OVW-F01-06`](./optical-proofs/OVW-F01-06.svg) / [`OVW-F05-03`](./optical-proofs/OVW-F05-03.svg) / [`OVW-F03-04`](./optical-proofs/OVW-F03-04.svg)

SVG内の端末、サービス、素材表現は比較条件を揃えるためのモックアップであり、実在する導入、製品、オフィス、製造結果を示さない。

## 評価方法

`brand/BRAND_GUIDELINE.md` と `docs/OPERATING_MANUAL.md` に従い、好みより信頼性、長期整合性、可読性を優先した。

- 指定サイズは、既存の96px / 48px検証と同じく **SVGの表示幅** と解釈した。
- 3案を同一viewBox、同一表示幅、Midnight Black / Whiteの単色で比較した。
- 同じIDの光学補正前後を比較し、線幅、重心、字間、最終E、R、V以外は変更していない。
- 実環境は横長表示と正方形表示を分けて判定した。SNSのcoverで成立してもavatarで失敗する場合、媒体全体は `Degraded` とした。
- 物理媒体はSVGモックアップでの形状評価に限定し、製造再現性は `Unverified` とした。

判定記号:

- **Pass:** 読字と候補固有の特徴が用途上維持される。
- **Degraded:** `VERSE`は読めるが、特徴、精度、または媒体内の一部配置が弱い。
- **Fail:** 読字または識別に必要な形が安定しない。

## 光学補正

元の探索SVGは変更していない。補正物は同じ3候補の試験マスターであり、新しい候補IDではない。

| 候補 | 元の値 | Optical proof | 補正意図 |
| --- | --- | --- | --- |
| `OVW-F01-06` | stem `24`; gaps `27/27/27/27`; V `128, apex 0`; R `bowl 86, drive 0`; E extension `39` | stem `24.5`; gaps `25/27/27/27`; V `126, apex +1`; R `bowl 84, drive +1`; E extension `42` | 斜線後のV–E空白を締め、R上部の塗りを軽くし、最終Eの突出を64pxで約1px残す。 |
| `OVW-F05-03` | stem `24`; gaps `27/27/27/27`; V `126, apex -3`; R `bowl 86, drive 0`; E extension `34` | stem `23.5`; gaps `26/27/28/27`; V `127, apex -1`; R `bowl 84, drive +1`; E extension `40` | 丸端の視覚的な塗り太りと左重心を抑え、短く見える丸い最終Eを補う。 |
| `OVW-F03-04` | stem `25`; gaps `17/21.2/25.4/30.6`; V `128, apex 0`; R `bowl 86, drive -0.6`; E extension `30` | stem `24.5`; gaps `18/22/26/30`; V `126, apex +1`; R `bowl 85, drive 0`; E extension `35` | 広がる韻律を整数に近い滑らかな進行へ整え、F01へ同化しない範囲で最終Eを残す。 |

補正後の最終E実突出は、E幅112に対して `OVW-F01-06 = 15.12 units`、`OVW-F05-03 = 13.12 units`、`OVW-F03-04 = 8.12 units`。`S`固有のパラメータは変更していない。全体線幅の変更がSにも及ぶ点だけは、許可された線幅補正として扱った。

### 補正後も残る問題

- F01の最終Eは64pxで残るが、強めるほどUIの横線や速度表現へ近づく。これ以上は延ばさない。
- F05は丸端が全字へ適用される構造のため、許可範囲内の補正だけではFriendly SaaS感を除けない。
- F03の韻律は方向を維持したが、96px以下では文字間差がラスタ丸めへ吸収されやすい。
- 正位置と反転で同じgeometryを使用している。正式マスターでは、IBMのような正反転別の光学補正を実素材で検証する必要がある。

## サイズ別視認性

viewBoxは `1000 × 240`、cap heightは160。したがって16px幅で実際のcap heightは2.56pxしかない。

| 表示幅 | cap height | F01 / F03 stem | F05 stem | `OVW-F01-06` | `OVW-F05-03` | `OVW-F03-04` |
| ---: | ---: | ---: | ---: | --- | --- | --- |
| 16px | 2.56px | 0.39px | 0.38px | Fail | Fail | Fail |
| 24px | 3.84px | 0.59px | 0.56px | Fail | Fail | Fail |
| 32px | 5.12px | 0.78px | 0.75px | Fail | Fail | Fail |
| 48px | 7.68px | 1.18px | 1.13px | Degraded | Degraded | Degraded |
| 64px | 10.24px | 1.57px | 1.50px | Degraded | Degraded | Degraded |
| 96px | 15.36px | 2.35px | 2.26px | Pass | Pass | Degraded |
| 256px | 40.96px | 6.27px | 6.02px | Pass | Pass | Pass |
| 1024px | 163.84px | 25.09px | 24.06px | Pass | Pass | Pass |

### 運用上の暫定下限

- **推奨幅:** 96px以上。F03の韻律を確実に見せる場合は256px以上。
- **例外下限:** 64px。短時間表示、低密度画面、加工物には使用しない。
- **使用不可:** 16–32pxのフルワードマーク。48pxも識別子として単独使用しない。

この結論は「どの案が16pxで最もましか」ではなく、「3案ともwordmark-onlyでは要件を満たさない」というStress Testの結果である。

## 利用環境比較

| 環境 | `OVW-F01-06` | `OVW-F05-03` | `OVW-F03-04` | 観察 |
| --- | --- | --- | --- | --- |
| GitHub | Degraded | Degraded | Degraded | Organization headerでは成立。正方形avatarでは失敗。 |
| X | Degraded | Degraded | Degraded | Coverでは成立。avatarとタイムライン縮小で失敗。 |
| LinkedIn | Degraded | Degraded | Degraded | Company cover / headerでは成立。正方形logo枠では弱い。 |
| Website Header | Pass | Pass | Pass | 128px以上と十分なclear spaceで安定。 |
| Favicon | Fail | Fail | Fail | 16 / 32pxのフルワードマークは構造的に不成立。 |
| iPhone | Fail | Fail | Fail | App iconの正方形・実表示サイズに対して横長すぎる。 |
| Android | Fail | Fail | Fail | Adaptive iconのsafe zoneへ入れるとさらに小さくなる。 |
| MacBook | Pass | Pass | Pass | 大判・単色では成立。F01/F03は筐体の精密さと調和。 |
| Tシャツ | Pass* | Pass* | Pass* | 大判シルク印刷想定では成立。`*` 実刷り未確認。 |
| 名刺 | Pass* | Pass* | Pass* | 約32mm幅想定で読字可能。`*` 用紙と印刷方式は未確認。 |
| Keynote | Pass | Pass | Pass | タイトル、表紙、sign-offで十分な余白を確保できる。 |
| 印刷 | Degraded* | Degraded* | Degraded* | 8mm幅ではcap 1.28mm。実印刷とインクゲイン確認が必要。 |
| 刺繍 | Degraded* | Degraded* | Degraded* | 約50mm幅でもstemは約1.2mm。糸・生地・補正値に依存。 |
| レーザー刻印 | Degraded* | Degraded* | Degraded* | 約35mm幅で形は残るが、素材と焼け幅で角・丸端が変わる。 |
| 看板 | Pass* | Pass* | Pass* | 遠距離読字は良好。施工図、照明、視認距離は未検証。 |

`*` はSVGモックアップ上の判定であり、物理試作のPassを意味しない。

## ブランド採点

各軸を1–5点で評価し、VERSEの原則に合わせて重み付けした。数値は観察を比較可能にするためのデスクスコアであり、正式採用の確率ではない。

| 評価軸 | 重み | `OVW-F01-06` | `OVW-F05-03` | `OVW-F03-04` |
| --- | ---: | ---: | ---: | ---: |
| 信頼性 | 20 | 4 | 4 | 4 |
| 未来感 | 10 | 4 | 4 | 3 |
| 静けさ | 10 | 5 | 4 | 5 |
| 可読性 | 20 | 3 | 3 | 3 |
| 記憶性 | 10 | 4 | 4 | 3 |
| 10年後も古くならないか | 15 | 5 | 3 | 4 |
| VERSEらしさ | 15 | 5 | 4 | 4 |
| **加重合計 / 100** | **100** | **84** | **73** | **74** |

可読性を全案3点としたのは、通常のワードマーク幅では読める一方、今回指定された16–32pxと正方形接点に共通のFailがあるため。F03とF05の1点差は評価誤差内とみなす。

## Candidate review

### OVW-F01-06 — Direct continuation

**長所**

- 最終Eだけで「次へ続く」を示し、VERSEという語を壊さない。
- 角型の骨格、抑制された一つの記憶点、広い媒体耐性が、信頼性と静けさに最も合う。
- Website Header、Keynote、名刺、筐体、看板で主張と余白の均衡が安定する。
- 流行的なAI記号、gradient、sparkle、独立シンボルに依存しない。

**短所**

- 64px未満では最終Eの差が弱くなり、一般的な幾何学ワードマークへ戻る。
- `VER`の語形、V始まり、角型モノクロ、テック文脈がVercelへ近い。
- Eをさらに延ばすとUIの水平線、速度、物流系表現へ寄る。
- favicon / app icon問題は解決しない。

**改善案**

- 現在のextension `42`を上限として、正反転と実ラスタで線幅だけを再評価する。
- R脚接合部のink trapとV頂点を、印刷・刺繍・レーザーの素材別に確認する。
- 1秒 / 5秒の無説明テストで、`VERSE`読字、Vercel誤認、最終Eの再認を測る。

**採用判断**

正式採用しない。3案の中では次の第三者認知・商標・実素材検証へ進めるlead proofとする。

### OVW-F05-03 — Human precision

**長所**

- 丸い接点が、人間的な温度を説明なしでも最も直接に伝える。
- 大判デジタル、衣類、プレゼンテーションで親しみと記憶性がある。
- Vの偏心を弱め、R上部を軽くしたことで重心は安定した。

**短所**

- 全字の丸端が2020年代のFriendly SaaSワードマークに見えやすく、10年耐久性を下げる。
- 「丸＝人間的な温かさ、幾何＝技術的精度」という説明原理がOpenAIの公式説明と近い。
- Linear / Stripeともカテゴリー上の距離が近く、VERSE固有のOpen continuationより一般的な親しみが先に立つ。
- 丸端とR接合はインク、糸、レーザーで塗り太りしやすい。

**改善案**

- 新案化せず、R接合部だけの局所線幅と反転時の白抜けを実素材で測る。
- ブランド説明ではHuman and technicalを主見出しにせず、VERSE固有のcontinuationを先に置く。
- 第三者テストでF01より明確な温度・記憶性の上昇が確認できない場合は継続しない。

**採用判断**

正式採用しない。challengerとして条件付き保留。構造的な既視感を補正だけで解消できない点を採用リスクとする。

### OVW-F03-04 — Expanding cadence

**長所**

- 記号を加えず、文字間の時間と余白でOpen continuationを表現する。
- 3案で最も静かで、看板、Keynote、長期的な企業ワードマークとして疲れにくい。
- 角型の単色骨格は印刷・筐体・サインの工学的文脈と相性がよい。

**短所**

- 独自性が字間へ依存し、96px以下で単なるカーニング差または汎用ワードマークへ戻る。
- 5秒後に再認できる単一の記憶点がF01/F05より弱い。
- 小サイズで特徴が消えた後は、F01と同じくVercel / Linear方向へ距離が縮む。
- F01と同程度まで最終Eを延ばすと、ファミリーの存在理由を失う。

**改善案**

- `18/22/26/30`の進行を維持し、OS別1xラスタで丸めを確認する。
- extension `35`はF01より弱い署名として実測し、必要でも39を超えない。
- 5分後再認テストで、余白の韻律がブランド記憶へ寄与するか確認する。

**採用判断**

正式採用しない。endurance controlとして保留。デスクスコアはF05を1点上回るが、記憶性の実証なしに第二候補へ昇格させない。

## 競合との距離

距離スコアは `5 = 遠い`、`1 = 近い`。視覚・説明・カテゴリ上の相対評価であり、商標クリアランスではない。

| 競合 | 現行シグネチャと比較観点 | F01 | F05 | F03 |
| --- | --- | ---: | ---: | ---: |
| Apple | 独立した具象シルエットが主要識別子。白黒以外の共通構造が少ない。 | 5 | 5 | 5 |
| Stripe | ワードマーク中心で、公式配布色を限定。F05は親しみのあるSaaS語調へ近い。 | 4 | 3 | 4 |
| IBM | 大文字・工学的精度・水平リズムがF01/F03と近いが、8-bar構造は明確に異なる。 | 3 | 4 | 3 |
| OpenAI | 形状は遠い。F05のHuman + technicalという説明原理がBlossomの公式説明へ近い。 | 4 | 2（思想） / 4（形） | 4 |
| Linear | wordmark、狭所用logomark、SNS用iconを使い分けるモノクロ中心のSaaSブランド。 | 3 | 2–3 | 3 |
| Vercel | `VERSE` / `VERCEL`の`VER`、V始まり、モノクロ、角型幾何学、テック文脈が重なる。 | 2 | 3 | 2 |
| Notion | name / wordmarkに加え白黒cubeを主要資産とし、識別構造が異なる。 | 5 | 4 | 5 |

### 類似リスクの判断

- **最大の視覚・語形リスクはVercel。** F01/F03は三角symbolを持たない点で構造は異なるが、名称とカテゴリまで近い。正式採用前に日本・米国を含む商標調査と、第三者による1秒誤認テストが必要。
- **F05の最大リスクはOpenAIとの説明原理。** 形は似ていないが、丸を人間的温度、幾何を技術的精度とする説明が派生的に聞こえる。VERSE固有の「次の一節」へ説明を戻す必要がある。
- **Linear / Stripeとの距離はカテゴリー既視感。** F05の丸端、F03の特徴消失後の汎用性が近さを生む。
- **IBMから学ぶべきは形より運用。** 1972年以来の基本形と、正位置 / 反転で別々に行う光学補正は、10年運用の参考になる。
- **Apple / Notionとは遠い。** 白黒と静けさは共通するが、主要識別子の構造が異なるため混同可能性は低い。

## 採用ゲートと残るリスク

今回の範囲では、次の採用ゲートを通過していない。

- 5–10名による5秒無説明読字、1秒競合誤認、5分後再認テスト
- 日本・米国を含む文字商標・図形商標・類似ロゴの専門調査
- 8mm印刷、約50mm刺繍、約35mmレーザー刻印、実看板距離の物理試作
- 1x / 2x、主要OS / browser、OLED / LCDでの実ラスタ確認
- 正位置 / 反転用の別光学マスター
- 将来の正方形接点を扱うブランドシステム方針

正方形接点の解決には別の設計判断が必要だが、今回は新しいロゴ、モノグラム、アイコンを追加しない。

## Final decision

**No selection. No approved logo.**

`OVW-F01-06`は次の証拠を集めるlead proofであり、正式ロゴではない。`OVW-F03-04`と`OVW-F05-03`も探索状態を維持する。Brand Review Reportをもって本フェーズを終了する。

## 参照資料

### VERSE

- [`brand/BRAND_GUIDELINE.md`](../../../../brand/BRAND_GUIDELINE.md)
- [`docs/OPERATING_MANUAL.md`](../../../../docs/OPERATING_MANUAL.md)
- [Open Verse Wordmark — First Review](../REVIEW.md)

### 競合公式資料

- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple)
- [Stripe Newsroom — Information and assets](https://stripe.com/newsroom/information)
- [IBM Design Language — 8-Bar](https://www.ibm.com/design/language/ibm-logos/8-bar/)
- [OpenAI Design Guidelines](https://openai.com/brand/)
- [Linear Brand Guidelines](https://linear.app/brand)
- [Vercel Geist — Brands](https://vercel.com/geist/brands)
- [Notion Trademark Usage Guidelines](https://www.notion.so/Notion-Trademark-Usage-Guidelines-9826313c686a4f6e9d8a48347162714b)

競合資料の確認日: 2026-07-12。
