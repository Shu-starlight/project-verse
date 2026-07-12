# Contributing to VERSE

VERSEへの貢献に関心を持っていただき、ありがとうございます。本書はDay Zero時点の基本手順です。実装技術と自動化コマンドは未決定のため、確定後に更新します。

## 1. Before you start

1. `README.md` と `docs/OPERATING_MANUAL.md` を読む。
2. 関連する `brand/`、`design/`、`docs/ARCHITECTURE.md`、`docs/DECISIONS/` を確認する。
3. 既存のIssue、Pull Request、作業ツリーを確認し、重複や上書きを避ける。
4. 変更の目的、対象範囲、完了条件を短く説明できる状態にする。

大きな仕様変更、外部サービスの導入、個人情報を扱う機能、不可逆なデータ変更は、実装前にIssueまたは提案文書で合意を得てください。

## 2. Branch workflow

Day Zeroの初期コミット後は、原則として `main` へ直接コミットしません。最新の `main` から目的ごとのブランチを作り、Pull Requestで統合します。

```sh
git switch main
git pull --ff-only
git switch -c feature/short-description
```

変更の種類にかかわらず `feature/*` を既定とします。例外的な接頭辞が必要な場合は、リポジトリ管理者と方針を確認し、Pull Requestで理由を明らかにしてください。ブランチは短命にし、1つの目的に絞ります。

## 3. Make focused changes

- 既存の構造とスタイルを尊重し、必要な範囲だけを変更する。
- 不要な依存関係、推測に基づく抽象化、無関係なリファクタリングを避ける。
- 暫定対応には理由、制約、撤去条件を残す。
- 仮データは明示し、存在しない実績、顧客、人物、数値を事実として扱わない。
- コードの変更に合わせ、関連する文書とテストも更新する。
- 長期的な設計判断はADRとして `docs/DECISIONS/` に記録する。

## 4. Commit messages

コミットは、小さく意味のある単位に分けます。推奨形式は次のとおりです。

```text
<type>: <concise summary>
```

例:

```text
docs: clarify public communication rules
fix: preserve focus after navigation closes
```

`feat`、`fix`、`docs`、`refactor`、`test`、`chore` などのtypeを使えます。変更理由やトレードオフが件名から分からない場合は、本文で説明してください。

## 5. Verification

変更に最も関連する検証を実行します。技術スタック確定後は、リポジトリで定義されたテスト、lint、型検査、buildをすべて実行します。それまでは、少なくとも次を確認してください。

- Markdownのリンク、見出し、コード例が正しい。
- 事実、計画、探索中の構想が区別されている。
- 変更ファイルに秘密情報や個人情報がない。
- 依頼と無関係なファイルを変更していない。

実行できない検証は省略を隠さず、Pull Requestに理由と未確認範囲を書きます。

## 6. Pull Requests

Pull Requestには次を含めます。

- **Why:** 解決する問題と、今取り組む理由
- **What:** 変更内容と対象外
- **How verified:** 実行した検証と結果
- **Risk:** 既知のリスク、影響範囲、ロールバック方法
- **Visuals:** UI変更がある場合の比較画像または確認方法
- **Decision record:** 関連するADRやIssue

レビュー可能な大きさに保ち、フィードバックへの対応内容または対応しない理由を明記してください。

## 7. Review priorities

レビューでは、次の順序を重視します。

1. 利用者とブランドに対する正しさ、信頼性
2. セキュリティ、プライバシー、安全性
3. アクセシビリティと主要な利用環境
4. 保守性、テスト可能性、運用可能性
5. 表現や実装スタイルの一貫性

好みの提案は、必須の修正と区別してください。人ではなく変更を批評し、理由と影響を具体的に伝えます。

## 8. Security and responsible disclosure

- APIキー、トークン、個人情報、非公開データをIssue、Pull Request、コミットに含めないでください。
- 実データをサンプルやテストへ転用しないでください。
- セキュリティ上の問題を公開Issueへ詳細に記載しないでください。公開前の連絡経路はまだ定義されていないため、発見時は機密を保持し、リポジトリ管理者が指定する非公開経路を確認してください。

## 9. Documentation and ADRs

文書は現在の実態に合わせます。重要な決定は、既存ADRを後から書き換えて履歴を消すのではなく、新しいADRで置き換えます。ADRには少なくとも、日付、状態、背景、決定、理由、影響を含めてください。

## 10. Definition of done

`docs/OPERATING_MANUAL.md` のDefinition of Doneを満たし、変更内容、検証結果、残るリスクをPull Requestで共有した時点で、レビューを依頼できます。統合後に文書と実態が食い違わないことまでが貢献の範囲です。
