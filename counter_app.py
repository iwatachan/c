import tkinter as tk 
#スーパークラスがない場合は(object)とつけなくてもOK 
class CounterApp: 
    def __init__(self, master): 
# master はtkinter のルートウィンドウ（Tkインスタンス）を参照 
        self.master = master 
# ウィンドウのタイトルを設定 
        self.master.title("カウンターアプリ改変版") 
# ウィンドウサイズを設定 
        self.master.geometry("300x200") 
# カウンターの初期値を0に設定 
        self.count = 0 
# カウントを表示するラベルを作成 
        self.label = tk.Label(self.master, text="へぇー: 0") 
# ラベルをウィンドウに配置 
        self.label.pack() 
# カウントアップボタンを作成。クリック時にincrementメソッドを呼び出す 
        self.button = tk.Button(self.master, text="へぇー", 
        command=self.increment, fg="red") 
# ボタンをウィンドウに配置 
        self.button.pack() 
    def increment(self): 
# カウントを1増やす 
        self.count += 1 
# ラベルのテキストを更新して新しいカウントを表示 
        self.label.config(text=f"へぇー: {self.count}") 
        root = tk.Tk() 
        app = CounterApp(root) 
        root.mainloop()