# Open Verse Wordmark — 100 Explorations

> Status: Exploratory. None of these studies is an approved VERSE logo.

`VERSE` の文字そのものへ「次の一節が続く余白」を持たせるための、比較可能なベクター探索です。100個の完成ロゴを装うのではなく、同じ骨格と条件で100個の造形仮説を検証します。

## Review boards

- [100案コンタクトシート](./contact-sheet.svg)
- [96px / 48px縮小検証](./small-size-sheet.svg)
- [一次選抜12案](./shortlist-sheet.svg)
- [100案カタログ](./catalog.md)
- [一次レビュー](./REVIEW.md)
- [トップ3 Brand Stress Test](./stress-test/README.md) — `Exploratory / No selection`
- [OVW-F01-06 Inevitable Refinement](./inevitable-refinement/README.md) — `Exploratory / Single lead / No adoption`
- [OVW-F01-06 Institutional Growth](./institutional-growth/README.md) — `Exploratory / Same lead / Trusted-signature growth / No adoption`
- [生成マニフェスト](./manifest.json)

## Exploration families

| Family | Focus | Role |
| --- | --- | --- |
| F01 — Final-E Next Arm | 最終Eの中線を先へ伸ばす | Primary exploration |
| F02 — E Open Frame | 最終Eの三辺比率で開放をつくる | Supporting exploration |
| F03 — Expanding Cadence | 語末へ広がる字間リズム | Primary exploration |
| F04 — Forward Terminal Cuts | 終端面だけに前進性を与える | Boundary exploration |
| F05 — Human Joints | 幾何学へ人間的な接合を加える | Primary exploration |
| F06 — Open R | Rのボウルを開き、中央へ意志を置く | Boundary exploration |
| F07 — Linked Pairs | 隣接文字を限定的に接続する | Boundary exploration |
| F08 — Single Horizon Cut | 最終Eへ単一の切断・継続を置く | Boundary exploration |
| F09 — Agency V | Vの幅と重心に主体性を持たせる | Supporting exploration |
| F10 — Turning S | Sの張力で一節の転回を示す | Primary exploration |

## Fixed conditions

- すべて大文字 `VERSE` として読めること。
- ロゴ部分はフォントを使わず、SVGのpathとprimitiveで構築すること。
- Midnight Black `#070A12` とWhite `#FFFFFF` の単色で成立すること。
- 色、グラデーション、モーションで弱い造形を補わないこと。
- 脳、回路、sparkle、無限記号、六角形、発光グラデーション、上向き矢印、結び目構造を避けること。
- 各SVGに固定viewBox、`title`、`desc`、探索メタデータを含めること。

## Quality gates

1. 説明なしで `VERSE` と読める。
2. 最終Eの継続が、矢印やUI記号へ誤読されない。
3. 96px / 48px幅と明暗背景で主要な特徴が残る。
4. 単色印刷、刺繍、レーザー刻印へ単純化できる。
5. 会社・プロダクトのアーキテクチャが承認された後も、同じマスターブランド規律で運用できる。
6. 類似図形・商標調査を通過するまで正式採用しない。

## Regenerate and verify

依存関係はありません。Python標準ライブラリだけで、100案と比較資料を再生成します。

```sh
python3 design/explorations/open-verse-wordmark/generate.py
python3 design/explorations/open-verse-wordmark/generate.py --check
```

生成器は100件のID、SVG XML、アクセシブルなメタデータ、単色制約、形状ハッシュの一意性、マニフェストとカタログの整合を検証します。

## Important limitation

これは方向探索であり、最終ロゴ、商標クリアランス、完成したタイプデザインではありません。一次選抜後に、字形の光学補正、実利用モック、類似調査、第三者による可読性評価が必要です。

Brand Stress Test後の追加造形は、lead proof `OVW-F01-06`の輪郭精度と運用検証だけに限定しています。新案や追加symbolは作成していません。

2026-07-13のInstitutional Growthは、同じ`OVW-F01-06`からラグジュアリーファッションのカテゴリコードを減らし、信頼、堅牢さ、制度的な強さを検証する成長フェーズです。別候補、正式採用、`RE:VERSE`の直接造形は追加していません。
