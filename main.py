
from flask import Flask, request, render_template
import random  # ランダムデータ作成のためのライブラリ

app = Flask(__name__)


# 1. プロジェクトのトップページ
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先と結果表示画面

@app.route('/janken/play', methods=["POST"])
def janken_play():

    # プレイヤーの名前を取得
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    
    # プレイヤーの手を取得
    hand = request.form.get("hand", None)

    # 接待モードの状態を取得
    is_settai = request.form.get("is_settai") == "on"

    if is_settai:
        # 手が未選択の場合はグーとして扱う
        if hand is None:
            hand = "rock"

        # プレイヤーの手に必ず負ける手をCPUが出す
        losing_hands = {
            "rock": "scissor",
            "scissor": "paper",
            "paper": "rock"
        }
        cpu = losing_hands[hand]

    else:
        # 通常モードではランダムに手を決める
        cpu = random.choice(["rock", "scissor", "paper"])

    # 勝敗判定
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)

        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)

        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
            else:
                result_message = "{}の負け".format(name)

        else:
            result_message = "後出しはダメです。"

    # プレイヤーが勝利したかを判定
    is_win = (
        (hand == "rock" and cpu == "scissor")
        or (hand == "scissor" and cpu == "paper")
        or (hand == "paper" and cpu == "rock")
    )

    
    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu,
        is_win=is_win
    )



# 占いアプリの入力画面
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 占いアプリの結果画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "")
    birthday = request.form.get("birthday", "")

    # 占い計算は次のステップで実装
    message = "占い結果の計算機能は準備中です。"

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday,
        message=message
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
