# ADR 0001: Establish the Day Zero project foundation

- **Status:** Accepted
- **Date:** 2026-07-12
- **Decision owners:** Project VERSE
- **Scope:** Repository structure, source-of-truth documents, and initial contribution workflow

## Context

Project VERSEは、特定のWebサイトだけを作るのではなく、思想、事業、デザイン、コード、発信を一貫して育てる長期的なプロジェクトとして始まります。

Day Zeroでは実行可能なプロダクトも確定した技術スタックもありません。一方で、実装を先行させると、ブランドの主張、設計判断、作業方法が別々に増え、短期的な選択を長期の前提として固定する恐れがあります。将来の複数アプリケーションを見越しつつも、必要性が検証されていないツールや依存関係を導入しない基盤が必要です。

## Decision

次のDay Zero基盤を採用します。

1. ブランド、デザイン、運営・技術文書をMarkdownでリポジトリに保存し、コードと同じ履歴・レビューの対象にする。
2. 将来の実行単位を置く `apps/` と、検証済みの共有資産を置く `packages/` を予約し、モノレポとして発展できる構造にする。
3. Day Zeroではフレームワーク、言語、パッケージマネージャー、クラウド、データベースを選定しない。具体的な要件が生まれた時点で比較し、必要な決定をADRに残す。
4. `docs/OPERATING_MANUAL.md` を横断的な作業原則、`brand/BRAND_GUIDELINE.md` をブランド表現、`design/DESIGN_SYSTEM.md` をデザイン仕様、`docs/ARCHITECTURE.md` を技術境界の初期参照先とする。
5. 長期的な影響を持つ意思決定と理由を `docs/DECISIONS/` の連番ADRに記録する。
6. `main` は常に安定させる。空のリポジトリを確立する初期コミットのみ直接コミットを許可し、それ以降は原則として `feature/*` ブランチとPull Requestで変更する。

## Rationale

- 先に「なぜ」と判断基準を共有することで、ブランド、デザイン、技術の局所最適を減らせる。
- MarkdownはDay Zeroで十分に単純で、特定ツールへの依存なく差分と履歴をレビューできる。
- `apps/` と `packages/` の境界だけを予約することで、将来の選択肢を残しながら、未検証のビルド基盤を抱えずに済む。
- ADRによって、結論だけでなく当時の制約と理由を将来の作業者が検証できる。
- Pull Requestを基本にすることで、`main` の安定性と判断の可視性を両立できる。

## Alternatives considered

### Start immediately with a website framework

却下しました。最初の実装対象と要件が確定しておらず、技術選定がブランドや利用者の必要性より先行するためです。

### Keep separate repositories for each future initiative

現時点では採用しません。Day Zeroでは共有する思想と判断の履歴が中心であり、分割による権限、リリース、規模上の利点はまだ確認できません。独立性が必要になった時点で再評価します。

### Store decisions only in issues or chat

却下しました。会話は重要ですが、長期的な参照性、変更との同時レビュー、リポジトリからの発見可能性が不足します。

## Consequences

### Positive

- 初期のブランド・運営・技術判断を一か所で参照できる。
- 実装前に、事実、計画、探索中の構想を区別できる。
- 技術スタックを要件に基づいて選ぶ余地を保てる。
- 将来のアプリケーションと共有資産に、初期の配置原則を提供できる。

### Costs and risks

- 文書を実態と同期し続ける保守コストが生じる。
- モノレポ構造が将来の組織・権限・リリース要件に合わなくなる可能性がある。
- 技術選定を保留するため、実装開始時には別途比較とADRが必要になる。
- 規則が目的化すると速度を下げるため、価値のない儀式を定期的に見直す必要がある。

## Follow-up

- Phase 1以降の具体的な要件が決まるまで、不要な依存関係やモノレポツールを追加しない。
- 最初のアプリケーションを開始する前に、要件、技術候補、デプロイ・運用責任をADRで決定する。
- 重要な学びや構造上の制約が変わった場合、本ADRを直接上書きせず、置き換えるADRを追加する。
