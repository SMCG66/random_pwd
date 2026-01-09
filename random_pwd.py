import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox
import random
import string
def generate_passwords():
    count = 50
    length = 9
    chars = string.ascii_letters + string.digits
    text_area.delete('1.0', tk.END)
    passwords = []
    for _ in range(count):
        pwd = ''.join(random.choices(chars, k=length))
        passwords.append(pwd)
    result_text = '\n'.join(passwords)
    text_area.insert(tk.END, result_text)
def copy_all():
    content = text_area.get('1.0', tk.END)
    if not content.strip():
        messagebox.showwarning("提示", "当前没有内容可复制")
        return
    window.clipboard_clear()
    window.clipboard_append(content)
    window.update()  # 保持剪贴板更新
    messagebox.showinfo("成功", "已复制所有密码到剪贴板！")
window = tk.Tk()
window.title("随机密码生成器")
window.geometry("400x500")
label = tk.Label(window, text="生成的50组密码 (支持鼠标选中复制):", font=("微软雅黑", 10), pady=10)
label.pack()
text_area = scrolledtext.ScrolledText(window, width=40, height=20, font=("Consolas", 11))
text_area.pack(padx=10, pady=5)
btn_frame = tk.Frame(window)
btn_frame.pack(pady=20)
btn_gen = tk.Button(btn_frame, text="🔄 重新生成", command=generate_passwords, width=15, height=2)
btn_gen.pack(side=tk.LEFT, padx=10)
btn_copy = tk.Button(btn_frame, text="📋 一键复制全部", command=copy_all, width=15, height=2, bg="#e1f5fe")
btn_copy.pack(side=tk.LEFT, padx=10)
generate_passwords()
window.mainloop()