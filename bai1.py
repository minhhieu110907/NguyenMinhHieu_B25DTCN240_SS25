from rich.table import Table
from rich.prompt import Prompt
from rich.console import Console

console = Console()

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0

    # PROPERTY
    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_name(self):
        return self._account_name
    
    @account_name.setter
    def account_name(self, value):
        self._account_name = value.strip().upper()


    # INSTANCE METHOD 
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else: 
            console.print("[red]Nạp tiền phải lớn hơn 0![/red]")


    def withdraw(self, amount):
        if self.__balance < amount + BankAccount.transaction_fee:
            console.print("[red]Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch![/red]")
        else:
            self.__balance -= (amount + BankAccount.transaction_fee)

    def display_info(self):
        columns = ["Tên ngân hàng", "Số TK", "Tên chủ TK", "Số dư hiện tại", "Phí giao dịch"]
        table = Table(title= "THÔNG TIN TÀI KHOẢN ")

        for c in columns:
            table.add_column(c)

        table.add_row(BankAccount.bank_name, self.account_number, self.account_name, str(self.__balance), str(BankAccount.transaction_fee)) 

        console.print(table)

    # Class Method
    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    # Static Method
    @staticmethod
    def validate_account_number(account_number):
        if account_number.isdigit() and len(account_number) == 10:
            return True
        
        return False
            
current_account = None

def new_account():
    global current_account
    account_number = Prompt.ask("Nhập số tài khoản 10 chữ số")
    if not BankAccount.validate_account_number(account_number):
        console.print("[red]Số tài khoản không hợp lệ![/red]")
        return
    
    name = Prompt.ask("NNhập tên chủ tài khoản").strip()
    if not name:
        console.print("[red]Tên tài khoản không được để trống![/red]")
        return
    
    current_account = BankAccount(account_number, name)
    print(f"""
Mở tài khoản thành công!
Số tài khoản: {current_account.account_number}
Tên chủ tài khoản: {current_account.account_name}
""")


def view_account_info():
    if current_account is None:
        console.print("[red]Vui lòng mở tài khoản (Chức năng 1) trước[/red]")
        return
    
    current_account.display_info()

def transaction():
    if current_account is None:
            print("Hệ thống chưa có thông tin tài khoản")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            return
    
    while True:
        choose = Prompt(f"""
--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
Chọn loại giao dịch (1-2)
    """)
        try:
            amount = int(Prompt.ask("Nhập số tiền giao dịch"))     
        except ValueError:
            console.print("[red]Số tiền giao dịch phải lớn hơn 0![/red]")

        if choose == "1":
            if current_account.deposit(amount):
                console.print(f"""
    [green]Nạp tiền thành công: +{amount:,} VND[/green]
    [green]Số dư mới: {current_account.balance} VN[/green]
    """)
            return
        
        elif choose == "2":
            if current_account.withdraw(amount):
                console.print(f"""
    [green]Rút tiền thành công: -{amount:,} VND[/green]
    [green]Phí giao dịch: {BankAccount.transaction_fee:,} VND[/green]
    [green]Số dư mới: {current_account.balance:,} VN[/green]
    """)        
                return
            else:
                console.print(f"[green]Số dư mới: {current_account.balance:,} VN[/green]")       
            return
        else:
            console.print("Lựa chọn không hợp lệ!")
            return


def update_account():
    if current_account is None:
            print("Hệ thống chưa có thông tin tài khoản")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            return
    
    console.print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    old_name = current_account.account_name

    new_name = Prompt.ask("Nhập tên mới").strip()
    if not new_name:
        console.print("[red]Tên tài khoản không được để trống![/red]")
        return
    
    if new_name != old_name:
        current_account.account_name = new_name
        console.print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
        return

def change_transaction_fee():
    if current_account is None:
            print("Hệ thống chưa có thông tin tài khoản")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
            return
    
    try:
        new_fee = int(Prompt.ask("Nhập phí giao dịch mới"))
        if new_fee < 0:

            print("Phí giao dịch không được âm")
            print(
                f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND"
            )
            return
        
        else:
            BankAccount.update_transaction_fee(new_fee)
            print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")
            return

    except ValueError:
        console.print("Phí giao dịch phải là số và lớn hơn 0!")


def exit_app():
    print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
    exit()


def main():
    menu = """
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
    """

    action = {
        "1": new_account,
        "2": view_account_info,
        "3": transaction,
        "4": update_account,
        "5": change_transaction_fee,
        "6": exit_app
    }

    while True:
        console.print(menu)

        choice = Prompt.ask("Chọn chức năng (1-6)", choices= ["1", "2", "3", "4", "5", "6"], show_choices= False)

        action[choice]()


if __name__ == "__main__":
    main()