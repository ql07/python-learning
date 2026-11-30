DEFAULT_GROUP = "未分组"

def confirm(prompt):
    while True:
        sure = input(prompt)
        if sure.lower() == 'y':
            return True
        elif sure.lower() == 'n':
            return False
        else:
            print("请重新输入！")


def add_contact(contacts):
    name = input("请输入姓名：").strip()
    if not name:                     # 遗产③补课：D6 空输入防线
        print("姓名不能为空")
        return
    phone = input("请输入电话：").strip()
    if not phone:
        print("电话不能为空")
        return
    existing = [int(k) for k in contacts if k.isdigit()]
    number = max(existing, default=0) + 1
    record = {"name": name, "phone": phone, "group": "未分组", "note": ""}
    contacts[str(number)] = record
    print(f"已添加: {name} (编号 {number} )")


def delete_contact(contacts):
    number = select_contact(contacts)
    if number is None:          # select 已经打印过"未找到"了，这里安静退场
        return
    print(f"{number} - {contacts[number]['name']}  {contacts[number]['phone']} [{contacts[number]['group']}]")
    if confirm("确认删除(y/n)"):
        del contacts[number]
        print("已删除")
    else:
        print("已取消")


def modify_contact(contacts):
    number = select_contact(contacts)
    if number is None:
        return
    print(f"{number} - {contacts[number]['name']}  {contacts[number]['phone']} [{contacts[number]['group']}]")
    if confirm("是否修改(y/n)"):
        while True:
            print("1、电话  2、分组  3、备注  0、取消")
            select = input("请选择要修改的内容：").strip()
            if select == '1':
                while True:
                    newphone = input("请输入新电话：").strip()
                    if newphone:
                        break
                    print("电话不能为空")
                contacts[number]["phone"] = newphone
            elif select == '2':
                groups = input("请输入分组：").strip()
                contacts[number]['group'] = groups if groups else "未分组"
            elif select == '3':
                contacts[number]['note'] = input("请输入备注内容：").strip()
            elif select == '0':
                print("已取消")
                break
            else:
                print("请输入正确内容！")
                continue
            print(f"{number} - {contacts[number]['name']}  {contacts[number]['phone']} [{contacts[number]['group']}]  {contacts[number]['note']}")
    else:
        print("已取消")


def select_contact(contacts):
    name = input("请输入姓名：").strip()
    if not name:
        print("姓名不能为空")
        return None
    temporary_list = find_by_name(contacts, name)
    if not temporary_list:
        print("未找到")
        return None
    if len(temporary_list) == 1:
        return temporary_list[0]
    elif len(temporary_list) > 1:
        for k in temporary_list:
            print(f"{k} - {contacts[k]['name']}")
        while True:
            selects = input("请选择联系人（编号）：")
            if selects not in temporary_list:
                print("请输入正确编号")
                continue
            return selects



def find_by_name(contacts, keyword):
    """返回所有 name 字段包含 keyword 的编号列表"""
    return [k for k, v in contacts.items() if keyword in v["name"]]


def query_contact(contacts):
    name = input("请输入查询人姓名：").strip()
    if not name:
        print("姓名不能为空")
        return
    matches = find_by_name(contacts, name)
    if not matches:
        print("未找到联系人")
        return
    for k in matches:
        print(f"{k} - {contacts[k]['name']}  {contacts[k]['phone']} [{contacts[k]['group']}]")


def show_contact(contacts):
    if not contacts:
        print("通讯录是空的")
    else:
        for k, v in contacts.items():
            note = v['note']
            if len(note) > 10:
                note = note[:10] + "…"
            remark = f"备注：{note}" if note else ""
            print(f"{k} - {v['name']}  {v['phone']} [{v['group']}]  {remark}")


def group_contacts(contacts):        # 名字先补上 s，第四次了
    if not contacts:
        return {}                    # 卫语句，空通讯录提前走

    groups = {}
    for k, v in contacts.items():    # 归类收集——这部分你已经写对了
        groups.setdefault(v["group"], []).append(k)

    ordered = {}                     # 排序装回的新字典
    for group_name in sorted(groups):      # 按排好的顺序遍历组名
        ordered[group_name] = groups[group_name]           # 填空①：这个组名的成员名单从哪个字典、用哪个 key 取？
    if DEFAULT_GROUP in ordered:
        members = ordered[DEFAULT_GROUP]  # ① 先把成员名单取出来揣好
        del ordered[DEFAULT_GROUP]  # ② 摘掉旧座位
        ordered[DEFAULT_GROUP] = members # ③ 重新入座——装回去的是谁？
    return ordered                        # 填空②：交出去的成品是谁？
