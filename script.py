import os
import json

def generate_github_emoji_json():
    # ====================== 【必须修改这3个参数】 ======================
    GITHUB_USERNAME = "2722550596"  # 替换成你的GitHub用户名
    GITHUB_REPO = "TuChuang"        # 替换成你的图床仓库名称
    GITHUB_BRANCH = "main"               # 分支名，默认main，不用改
    # =================================================================

    # 🔥 全部43个表情包【正确名称】（和你最终修复的完全一致）
    emoji_names = [
        "咪？疑惑黑猫",
        "戴礼帽傲娇黑猫",
        "没有礼帽地出现",
        "（离去）躺平黑猫",
        "流口水躺平黑猫",
        "光明地爬行黑猫",
        "健康并适度地爬行",
        "明亮的爬行黑猫",
        "戴礼帽正脸黑猫",
        "咪？疑惑黑猫",
        "被钱砸死的克猫",
        "克起来了（起床）",
        "诈尸！棺材黑猫",
        "一只迷茫的克猫经过",
        "贴成一团黑猫",
        "克苏鲁礼帽黑猫",
        "看似思考实则空白",
        "不可以穷穷",
        "大人，请用礼帽",
        "一只迷茫的克猫经过",
        "战术发呆",
        "萎（萎靡黑猫）",
        "爬来爬去",
        "（目移）",
        "进度呢",
        "（疯狂）",
        "纸盒克苏鲁黑猫",
        "为什么我的碗是空的",
        "被小克猫围观",
        "可爱兔子",
        "真的不可以吗…",
        "ruama脑袋",
        "遭蒙啦！",
        "被递小钱钱",
        "Power！",
        "（离去）躺平黑猫",
        "呆呆坐立黑猫",
        "做掉他，遵命",
        "失去梦想变成患者大列巴",
        "康康（探头）",
        "被rua脑袋",
        "感谢红包",
        "打劫，给我麻尼"
    ]

    # 获取所有表情包文件并按序号排序
    folder = "."
    support_formats = (".jpg", ".jpeg", ".png", ".gif")
    files = [f for f in os.listdir(folder) if f.startswith("表情包-") and f.lower().endswith(support_formats)]
    # 按数字序号1-43排序
    files.sort(key=lambda x: int(x.split("-")[1]))

    # 构建JSON数据
    emoji_list = []
    for file_name, name in zip(files, emoji_names):
        # GitHub图床标准Raw URL
        url = f"https://raw.githubusercontent.com/{GITHUB_USERNAME}/{GITHUB_REPO}/{GITHUB_BRANCH}/{file_name}"
        emoji_list.append({
            "name": name,
            "url": url
        })

    # 写入emojis.json文件（格式化输出）
    with open("emojis.json", "w", encoding="utf-8") as f:
        json.dump(emoji_list, f, ensure_ascii=False, indent=2)

    print("🎉 成功生成 emojis.json 文件！")
    print("✅ 包含全部43个表情包的GitHub图床链接")
    print("👉 直接将图片和json文件上传到你的GitHub图床仓库即可")

if __name__ == "__main__":
    generate_github_emoji_json()