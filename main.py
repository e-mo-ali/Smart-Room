from gui.app import InteriorDesignGUI
import tkinter as tk

def main():
    root = tk.Tk()
    app = InteriorDesignGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()