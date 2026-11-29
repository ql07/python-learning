import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "contacts.json")

def migrate(old_contacts):
    """旧格式 {名字: 电话} → 新格式 {编号: {name, phone, group, note}}"""
    new_contacts = {}
    # 盘点现有编号：把长得像数字的 key 收集成列表
    existing = [int(k) for k in old_contacts if k.isdigit()]
    # 起点 = 现有最大编号 + 1；default=0 兜底空列表（全新字典时从 1 开始）
    number = max(existing, default=0) + 1
    for key, value in old_contacts.items():   # 遍历旧字典（D2 的 items() 还记得吧）
        if not isinstance(value, str):
            new_contacts[key] = value
            continue
        # TODO 1: 造一条新记录，四个字段， group 和 note 用默认值
        record = {"name":key, "phone":value, "group":"未分组", "note":""}
        # TODO 2: 把 record 挂进 new_contacts，key 用编号
        new_contacts[str(number)] = record
        number = number + 1             # 发完一个号再发下一个
    return new_contacts


def save_contacts(contacts):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)

def load_contacts():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # ① 空字典直接放行（没有 value 可捞，不可能是旧格式）
            if not data:
                return data
            has_old = any(isinstance(v, str) for v in data.values())
            if has_old:  # ③ 是字符串 → 旧格式 → 转
                data = migrate(data)
            return data  # 无论转没转，都从这里出去


    except FileNotFoundError:
        return {}
