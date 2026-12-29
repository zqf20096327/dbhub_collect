# Tidbit HUD

[English](README.en.md) | 日本語

座標・向き・バイオーム・時刻・FPS などを、好きな場所に好きな見た目で画面に出せる Minecraft の HUD mod です（Fabric・クライアント専用）。

[![CurseForge](https://img.shields.io/badge/CurseForge-ダウンロード-F16436?logo=curseforge&logoColor=white)](https://www.curseforge.com/minecraft/mc-mods/tidbit-hud)
[![GitHub Releases](https://img.shields.io/github/v/release/tep3i-dev/Tidbit-HUD?label=GitHub%20Releases)](https://github.com/tep3i-dev/Tidbit-HUD/releases)

![Tidbit HUD の表示例](docs/images/hero.jpg)

## できること

- **必要な情報だけを選んで表示**: 座標・向き・バイオーム・日数と時刻・日の出と日没・リアル時刻・明るさ・FPS・コンパスの 9 種類。複数をひとつの枠に「まとめ」ることもできます。
- **置き場所を自由に**: 画面の四隅・上下左右・ホットバーの上から選び、そこから少しずつずらして微調整もできます。微調整の値は押して数値で打ち込めて、「0 に戻す」で元の位置に戻せます。
- **見た目を選べる**: 板つきの「カード」、すっきりした「文字だけ」、横に並べる「1 行」。大きさや文字の色、縁取り、板の濃さも変えられます。
- **日本語が読みやすい**: 日本語はドットフォント PixelMplus 10 で表示します（字間の詰まったゴシック体の k8x12 や、Minecraft 標準のフォントにも切り替えられます）。
- **プリセットですぐ始められる**: 遊び方に合わせた 8 種類の組み合わせを、押すだけで適用できます。
- **設定はゲームの中で**: プレビューを見ながら、その場で変えられます。

## プリセット

設定画面の「プリセット」タブで押すと、パーツの組み合わせが丸ごと置き換わります（文字だけ・1 行に敷いた板はオフになり、文字の色やフォントはそのままです）。あとから 1 つずつ直せます。直した設定は[自分のプリセット](#プリセット-1)として保存できます。

| プリセット | 内容 |
| --- | --- |
| 初期状態 | 左上に座標と時刻を文字だけで（入れた直後と同じ）<br>![初期状態](docs/images/preset_default.jpg) |
| 別カード | 左上に座標・向き・バイオーム、右上に時刻と日の出・日没<br>![別カード](docs/images/preset_cards.jpg) |
| ホットバー | ホットバーの上に座標と時刻を 1 行で<br>![ホットバー](docs/images/preset_subtle.jpg) |
| フィールド探索 | 右下に時刻・日没・方角・座標・バイオーム<br>![フィールド探索](docs/images/preset_field.jpg) |
| 時計 | 左上に時刻を大きく（ゲーム内時刻が既定。リアル時刻にも変えられる）<br>![時計](docs/images/preset_slowlife.jpg) |
| コンパス | 上にコンパス、左上に座標<br>![コンパス](docs/images/preset_compass.jpg) |
| 湧きつぶし・明るさ確認 | 座標と XZ の方角、上に明るさ（敵が湧く明るさなら赤く知らせる）<br>![湧きつぶし・明るさ確認](docs/images/preset_build.jpg) |
| ヘッダー | 1 行の情報帯、右上に FPS<br>![ヘッダー](docs/images/preset_stream.jpg) |

## 設定画面

**J** キーで開きます。Mod Menu を入れていれば、Mod 一覧の Tidbit HUD の歯車からも開けます。右側のプレビューに、変えた結果がすぐ映ります。

### パーツ

表示するパーツを選び、1 つずつ置き場所・見た目・大きさを決めます。同じ場所に置いたパーツは、一覧の上から順に積み重なります。

![パーツのタブ](docs/images/config_parts.jpg)

パーツごとに、次のような細かい設定もあります。

- 座標: ネザー換算を添える（オーバーワールドではネザーでの座標、ネザーではオーバーワールドでの座標）。X・Y・Z の文字は、赤・緑・青の色分けか、文字の色のままかを選べる
- 向き・コンパス: 方角を日本語・英語・XZ で表記（選ばなければゲームの言語に合わせ、日本語以外では英語）。コンパスのデザインはシンプル・目盛り・ライン・方位磁針から選ぶ
- 方位磁針: 見た目はリング（透ける輪と針）・フラット（平らな塗りのアイコン風）・文字盤（白い盤が N・E・S・W の文字ごと回る）の 3 種。横の方角の文字は消せる
- バイオーム: ゲームの言語での名前・英語名・コード名
- 日数と時刻: 両方・日数だけ・時刻だけ
- 明るさ: 敵が湧く明るさのときに知らせる
- FPS: 速さに応じて色分けする。小数点 1 位までの表示に切り替えられる

### 全体の設定

すべてのパーツに共通する見た目と、キー操作を決めます。

![全体の設定のタブ](docs/images/config_look.jpg)

タブの一番下の「キー操作」では、下の[キー操作](#キー操作)の 2 つのキーも変えられます。

- フォント: PixelMplus 10 / k8x12 ゴシック / Minecraft 標準（英数字は Minecraft のまま、日本語だけ変わる）
- 文字の色: 白・黄・緑・水色・橙・桃と、カスタム（色合い・鮮やかさ・明るさのスライダーか、`#RRGGBB` の入力で好きな色にできる。最後に作った色は覚えている）
- モノクロ: 文字・バッジ・アイコン・コンパスの印など、HUD の色をすべて灰色にする（板の濃さはそのまま）
- 文字の縁取り・影: 細い縁・太い縁・影・なし
- 板の濃さ、画面の端からの距離

### プリセット

![プリセットのタブ](docs/images/config_presets.jpg)

組み込みの 8 つの下の「自分のプリセット」で、今の設定を保存して、いつでも戻せます。

- 保存する中身: パーツの一覧（オフのパーツも）、文字の色・フォント・縁取り・モノクロ・板・端からの距離、時計で大きく出す時刻。HUD 全体の表示/非表示は含みません
- 押すと適用します。上書き・名前の変更・書き出し・削除ができます（上書きと削除は 2 回押し）
- 「書き出し」はプリセットを文字（JSON）としてクリップボードにコピーします。もらった文字は「コピーした文字から読み込む」で一覧に足せます（足すだけで、適用はしません）
- ファイルは `config/tidbithud-presets/` に 1 つずつあります（「フォルダを開く」で開けます）。このフォルダに置いたファイルは、次に設定画面を開くと一覧に出ます

## キー操作

| キー | 動作 |
| --- | --- |
| H | HUD の表示・非表示を切り替える |
| J | 設定画面を開く |

キーはゲームの「設定 → 操作設定 → キー割り当て」の Tidbit HUD の欄で変えられます。設定画面の「全体の設定」の一番下でも変えられます（保存先はゲームのキー割り当てと同じです）。

## 導入

必要なもの（Tidbit HUD 1.1.0）:

| | 必要な版 | ビルドに使った版 |
| --- | --- | --- |
| Minecraft（Java 版） | 26.4.1 | 26.4.1 |
| [Fabric Loader](https://fabricmc.net/) | 0.20.1 以上 | 0.20.1 |
| [Fabric API](https://modrinth.com/mod/fabric-api) | Minecraft 26.4.1 用 | 0.170.0+26.4.1 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | 26.4 以上 | 26.4.173 |
| Java | 25 以上 | 25 |
| （任意）[Mod Menu](https://modrinth.com/mod/modmenu): Mod 一覧から設定画面を開ける | Minecraft 26.4.1 用 | 22.0.0-rc.2 |

Forge・NeoForge には対応していません。

[CurseForge](https://www.curseforge.com/minecraft/mc-mods/tidbit-hud) か [GitHub Releases](https://github.com/tep3i-dev/Tidbit-HUD/releases) から、遊んでいる Minecraft の版に合う jar をダウンロードします。名前は `tidbithud-fabric-mc<Minecraft の版>-<mod の版>.jar` です（例: `tidbithud-fabric-mc26.4.1-1.1.0.jar`）。

版ごとの変更点は [CHANGELOG.md](CHANGELOG.md) にあります。

Tidbit HUD の jar を、上の mod と一緒に `.minecraft/mods` フォルダに入れて起動します。クライアント専用なので、サーバーに入れる必要はありません。

設定は `.minecraft/config/tidbithud.json` に保存されます。

## 開発者向け

- 雛形: FabricMC/fabric-example-mod（26.4 ブランチ）
- JDK 25 でビルドします（`gradle/gradle-daemon-jvm.properties` で Gradle を Java 25 で動かす）
- 起動: `./gradlew runClient`（Mod Menu も一緒に入る）
- ビルド: `./gradlew build` → `build/libs/tidbithud-fabric-mc<Minecraft の版>-<mod の版>.jar`（対応バージョンの表 `COMPATIBILITY.md` も同じ場所に出る）
- 画面の自動テスト: `./gradlew runClientGameTest`（撮影した PNG は `build/run/clientGameTest/screenshots/` に出る。この README の画像もここから作っています）
- README の画像: 上の撮影のあと `python -I tools/readme/make_images.py` で切り抜き・縮小して `docs/images/` に出す（Pillow が要る）

### フォントの変換

同梱の PixelMplus 10 は、配布元の TTF から次のコマンドで作っています。TTF は配布元から入手してパスを渡します。生成物は `src/client/resources/assets/tidbithud/` の `font/` と `textures/font/` に出ます。

```
python -I tools/font/bdf_to_bitmap_font.py <font.ttf> pmplus10 --ttf-size 10 --charset-from <k8x12.bdf>
```

同梱の k8x12 は、配布元の BDF（k8x12_bdf_2021-05-05.zip の k8x12.bdf）から次のコマンドで作っています。

```
python -I tools/font/bdf_to_bitmap_font.py <k8x12.bdf> k8x12
```

## ♡ 応援する

Tidbit HUD は無料で使えるオープンソースの mod です。気に入ったら、応援してもらえるとうれしいです。
応援の有無で、使える機能は変わりません。

- **GitHub Sponsors**：… 準備中

## ライセンス

- この mod のコードと画像: MIT License（[LICENSE](LICENSE)。Copyright (c) 2026 tep3i-dev）
- 非公式の mod です。Mojang・Microsoft の公式製品ではなく、承認も提携も受けていません
- スクリーンショットに写っている Minecraft のテクスチャなどの素材は、MIT License の対象外です（権利は Mojang・Microsoft にあります）
- 同梱のフォント PixelMplus 10（`src/client/resources/assets/tidbithud/font/` と `textures/font/` の生成物）: M+ FONT LICENSE。MIT ではなく、フォントのライセンスに従います。ライセンス文は `src/client/resources/assets/tidbithud/font/license_pixelmplus_*.txt` にあります。出典: http://itouhiro.hatenablog.com/entry/20130602/font
- 同梱のフォント k8x12（Copyright (C) 2015-2021 Num Kadoma）: フリーソフトウェア（改変の有無・商用か否かを問わず自由に利用・複製・再配布できる。無保証）。ライセンス文は `src/client/resources/assets/tidbithud/font/license_k8x12.txt` にあります。出典: https://littlelimit.net/k8x12.htm
