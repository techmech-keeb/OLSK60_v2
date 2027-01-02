# OLSK60 v2
60% OrthoLinear Keyboard w/ TrackPoint – Designed for Standard Keycap Compatibility

![OLSK60 v2 キーボード外観写真](https://github.com/user-attachments/assets/2aa9d79e-fb0d-4367-8551-9987699a8846)

OLSK60 v2 は、標準的なキーキャップセットに対応した、60% サイズの格子配列キーボードです。トラックポイントを搭載しているので、マウス操作もこの一台でできます。GH60 互換ケースに対応しており、好みのキーキャップやケースと組み合わせて使えます。

## ドキュメント

| やりたいこと | 読むページ |
|--------------|------------|
| 届いたキットを組み立てる | [組み立て](docs/build.md) |
| まず使ってみる | [はじめての 5 分](docs/quickstart.md) |
| カーソルの速さを合わせる | [トラックポイントを使う・合わせる](docs/trackpoint.md) |
| キーマップ（キーの割り当て）を確かめる | [レイヤーとキーマップ](docs/keymap.md) |
| キーマップを変える | [キーマップを変える](docs/vial.md) |
| 設定キーで変えられることを見る | [設定レイヤーの早見表](docs/settings.md) |
| LED の色の意味を知る | [LED の色と光り方](docs/led.md) |
| 打鍵音を鳴らす | [打鍵音を鳴らす](docs/sound.md) |
| ファームウェアを更新する | [ファームウェアを更新する](firmware/README.md) |
| 自分のモデルを知る・スペース列を変える | [モデルとレイアウトの違い](docs/models.md)・[分解とレイアウトの変更](docs/build-customize.md) |
| うまく動かない | [困ったとき](docs/troubleshooting.md) |

3D データ: [トラックポイントカバー](cad/trackpoint-cover/)（カスタマイズ用の STEP / STL ファイル）

> **v3.0.0 の公開（2026年10月8日）より前に購入された方へ:** 旧版（v2.x）のファームウェアが書き込まれています。[ファームウェアを更新する](firmware/README.md)の手順で v3 に更新してください。どちらが書き込まれているか分からない場合も、更新して問題ありません（キーボードに保存された設定は初期化されます）。

## 出荷時のキーマップ

![OLSK60 レイヤー0（基本レイヤー）のキーマップの図](docs/images/layer0-base.svg)

## 仕様

| 項目 | 内容 |
|------|------|
| 配列 | 直交（格子）配列 60 キー、60% サイズ |
| 接続 | USB Type-C |
| MCU | RP2040（UF2 形式でファームウェアを書き込み） |
| キーマップ | 5 レイヤー。設定ツール Vial で編集可能（Remap / VIA には対応していません） |
| 同時押し | 6 キーまで（標準的な USB キーボードと同じ） |
| ポインティングデバイス | トラックポイント（押し込みクリック対応、オートレイヤー機能） |
| ロータリーエンコーダ | オプション（最下段の右側、↓ キーの位置に取り付け可能） |
| LED インジケーター | 1 個（レイヤー・設定の状態を色で表示） |
| キースイッチ | ホットスワップソケット（MX 互換。v2.2 の 5-Split Space 専用の位置はソケットなし） |
| スタビライザー | 取り付け済み |
| ケース | GH60 互換 |
| キーキャップ | 標準的なキーキャップセットに対応 |

現行モデルは **v2.2**（2026年10月28日以降の出荷分）で、出荷時は 3-Split Space レイアウトです。トッププレートのスペース部分を付け替えて、5-Split Space・6.25U Space にも変更できます。モデルごとの違いは[モデルとレイアウトの違い](docs/models.md)にあります。

## 旧版をお使いの方へ

このリポジトリの説明は、ファームウェア **v3.1.0 以降**を前提にしています。

| お使いのファームウェア | 説明 |
|------------------------|------|
| v3.0.x | [v3.0.2 時点の説明](https://github.com/techmech-keeb/OLSK60_v2/tree/153b580f5554c609e665ec66a5212e8055407039) |
| v2.x | [v2.0.3 時点の説明](https://github.com/techmech-keeb/OLSK60_v2/tree/v2.0.3) |

## 購入

[![BOOTH](https://img.shields.io/badge/BOOTH-FC4D50?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iI2ZmZiIgZD0iTTMgM2gxOHYxOEgzVjN6bTIgMnYxNGgxNFY1SDV6bTIgMmgxMHYySDdWN3ptMCA0aDEwdjJIN3YtMnptMCA0aDEwdjJIN3YtMnoiLz48L3N2Zz4=&logoColor=white)](https://techmech.booth.pm/items/5896343)
[![遊舎工房](https://img.shields.io/badge/遊舎工房-Shop-181717?style=for-the-badge)](https://shop.yushakobo.jp/products/11324)

| 販売先 | 販売形態 | リンク |
|--------|----------|--------|
| BOOTH | Techmech keys 直営オンラインショップ | [商品ページ](https://techmech.booth.pm/items/5896343) |
| 遊舎工房 | 委託販売（店頭 & オンライン） | [商品ページ](https://shop.yushakobo.jp/products/11324) |

## サポート

商品に関するお問い合わせは、購入先を問わず **Techmech keys** までお願いします。[BOOTH の商品ページ](https://techmech.booth.pm/items/5896343)または [GitHub の Issues](https://github.com/techmech-keeb/OLSK60_v2/issues) からご連絡ください。

## ライセンス
このプロジェクトは [MIT ライセンス](LICENSE)の下で公開されています。
