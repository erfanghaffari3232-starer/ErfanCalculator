import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("ماشین حساب*سازنده:عرفان غفاری")
        self.window.geometry("300x400")
        self.window.resizable(False, False)
        
        # متغیرهای محاسبات
        self.current_input = ""
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        
        # ایجاد رابط کاربری
        self.create_display()
        self.create_buttons()
        
    def create_display(self):
        """ایجاد صفحه نمایش ماشین حساب"""
        display_frame = tk.Frame(self.window, height=50)
        display_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        display = tk.Entry(
            display_frame, 
            font=("Arial", 18), 
            textvariable=self.result_var, 
            justify="right", 
            state="readonly",
            bd=10,
            relief=tk.FLAT
        )
        display.pack(expand=True, fill="both")
    
    def create_buttons(self):
        """ایجاد دکمه‌های ماشین حساب"""
        buttons_frame = tk.Frame(self.window)
        buttons_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        # طرح‌بندی دکمه‌ها
        buttons_layout = [
            ['C', '±', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=']
        ]
        
        for i, row in enumerate(buttons_layout):
            for j, button_text in enumerate(row):
                # تنظیمات دکمه صفر برای گسترش در دو ستون
                if button_text == '0':
                    btn = tk.Button(
                        buttons_frame, 
                        text=button_text, 
                        font=("Arial", 14),
                        command=lambda x=button_text: self.button_click(x)
                    )
                    btn.grid(row=i, column=j, columnspan=2, sticky="ew", padx=2, pady=2)
                else:
                    btn = tk.Button(
                        buttons_frame, 
                        text=button_text, 
                        font=("Arial", 14),
                        command=lambda x=button_text: self.button_click(x)
                    )
                    btn.grid(row=i, column=j, sticky="ew", padx=2, pady=2)
                
                # تنظیم رنگ‌های مختلف برای انواع دکمه‌ها
                if button_text in ['÷', '×', '-', '+', '=']:
                    btn.config(bg="#FF9500", fg="white")
                elif button_text in ['±', '%']:
                    btn.config(bg="#FF9500", fg="white")
                elif button_text in ['C']:
                    btn.config(bg="#FF0000", fg="white")                
                else:
                    btn.config(bg="#FFFFFF", fg="black")
        
        # تنظیم وزن سطرها و ستون‌ها برای گسترش یکنواخت
        for i in range(len(buttons_layout)):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            buttons_frame.grid_columnconfigure(j, weight=1)
    
    def button_click(self, value):
        """مدیریت کلیک روی دکمه‌ها"""
        try:
            if value == 'C':
                # پاک کردن همه چیز
                self.current_input = ""
                self.result_var.set("0")
            
            elif value == '=':
                # محاسبه نتیجه
                if self.current_input:
                    # جایگزینی نمادهای ریاضی برای eval
                    expression = self.current_input.replace('×', '*').replace('÷', '/')
                    result = eval(expression)
                    self.result_var.set(str(result))
                    self.current_input = str(result)
            
            elif value == '±':
                # تغییر علامت
                if self.current_input:
                    if self.current_input[0] == '-':
                        self.current_input = self.current_input[1:]
                    else:
                        self.current_input = '-' + self.current_input
                    self.result_var.set(self.current_input)
            
            elif value == '%':
                # محاسبه درصد
                if self.current_input:
                    expression = self.current_input.replace('×', '×').replace('÷', '÷')
                    result = eval(expression) / 100
                    self.result_var.set(str(result))
                    self.current_input = str(result)
            
            else:
                # اضافه کردن عدد یا عملگر به ورودی
                if self.current_input == "0" and value not in ['÷', '×', '-', '+']:
                    self.current_input = value
                else:
                    self.current_input += value
                
                # نمایش با نمادهای ریاضی زیباتر
                display_text = self.current_input.replace('×', '×').replace('÷', '÷')
                self.result_var.set(display_text)
                
        except Exception as e:
            messagebox.showerror("خطا", "عملیات نامعتبر")
            self.current_input = ""
            self.result_var.set("0")
    
    def run(self):
        """اجرای برنامه"""
        self.window.mainloop()

# اجرای ماشین حساب
if __name__ == "__main__":
    calc = Calculator()
    calc.run()