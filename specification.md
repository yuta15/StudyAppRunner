# Specification

## どんな体験を作りたいのか

- Linux コンテナをカタログから選択して起動できる
- サービスコンテナをカタログから選択して起動できる
- CLI 接続可能なコンテナに接続できる
- サービス接続可能なコンテナに接続できる
- 複数のコンテナを利用した構成を作ることができる
- 指定したネットワーク構成でコンテナを起動できる
- 他のユーザーが利用しているコンテナには接続できない
- CLI 接続は WebSocket 経由で行う
- HTTP サービスは Runner の HTTP reverse proxy 経由で接続する
- TCP サービスは Runner が内部 TCP port に接続し、ブラウザ向けの UI/API 経由で操作できるようにする
- ユーザーは container の host port や internal port を直接意識しない

## ファーストリリースでやること

- Linux コンテナを 1 つ起動できる
- ブラウザから CLI 接続できる
- 自分の session のコンテナにだけ接続できる
- コンテナを停止・削除できる

## ファーストリリースでやらないこと

- 複数コンテナ起動
- コンテナ間 network 接続
- サービスコンテナ
- サービスコンテナへの接続
- HTTP/TCP proxy
- ユーザーのカスタム定義


RuntimeDefinitions
    image: RuntimeImageDefinitions
    spec: RutimeDefinitions
    access: 


RuntimeImageDefinitions
    image_id: UUID
    image_ref: str


RuntimeSpecDefinitions:
    cpu_limit: int
    memory_limit_mb: int


