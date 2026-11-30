from contacts_store import load_contacts, save_contacts
from contacts_ops import add_contact, show_contact, delete_contact, query_contact, modify_contact, confirm, group_contacts

def main():
    contacts = load_contacts()

    while True:
        print("---------1、添加----------")
        print("---------2、查看----------")
        print("---------3、删除----------")
        print("---------4、查询----------")
        print("---------5、修改----------")
        print("--------6、分组查看--------")
        print("---------0、退出----------")
        choice = input("输入你的选择:")
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            show_contact(contacts)
        elif choice == '3':
            delete_contact(contacts)
        elif choice == '4':
            query_contact(contacts)
        elif choice == '5':
            modify_contact(contacts)
        elif choice == '6':
            grouped = group_contacts(contacts)
            if not grouped:
                print("通讯录是空的")
            else:
                for group_name, numbers in grouped.items():
                    print(f"【{group_name}】共 {len(numbers)} 人")
                    for num in numbers:
                        person = contacts[num]
                        print(f"  {num}. {person['name']}  {person['phone']}")


        elif choice == '0':
            if confirm("是否保存通讯录？（y/n）"):
                save_contacts(contacts)
            break
        else:
            print("无效指令，请重新选择")

if __name__ == "__main__":
    main()