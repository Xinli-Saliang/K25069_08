
from flask import Flask, request, render_template
import random  # ランダムデータ作成のためのライブラリ

from datetime import datetime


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
    # 入力された名前と生年月日を取得
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "")

    # 初期値（入力不備の場合）
    rank = 1
    message = "入力不備で占えませんでした"

    if name and birthday:
        try:
            # 生年月日を日付として変換
            birth_date = datetime.strptime(birthday, "%Y-%m-%d")

            # 今日の日付と生年月日を整数に変換
            today_int = int(datetime.now().strftime("%Y%m%d"))
            birth_int = int(birth_date.strftime("%Y%m%d"))

            # 課題指定の計算式
            diff = abs(today_int - birth_int)
            index = (diff * len(name)) % 5

            # 5段階の占い結果
            results_table = [5, 1, 3, 2, 4]
            rank = results_table[index]

            # 各結果に対応するメッセージ
            messages = {
                1: "今日は慎重に行動すると良いでしょう。",
                2: "小さな幸運が訪れる予感です。",
                3: "新しいことに挑戦するチャンスです。",
                4: "努力が実を結ぶ素晴らしい一日です。",
                5: "最高の運勢！思い切った行動が吉です！"
            }

            message = messages[rank]

        except ValueError:
            # 生年月日が正しい日付ではない場合
            rank = 1
            message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        birthday=birthday,
        rank=rank,
        message=message
    )



if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
