import tkinter as tk

lst = (
    "Alpha",
    "Beta",
    "Gamma",
    "Delta",
    "Epsilon",
    "Zeta",
    "Eta",
    "Theta",
    "Iota",
    "Kappa",
    "Lambda",
    "Mu",
    "Nu",
    "Xi",
    "Omicron",
    "Pi",
    "Rho",
    "Sigma",
    "Tau",
    "Upsilon",
    "Phi",
    "Chi",
    "Psi",
    "Omega",
)

root = None
listbox = None
dialog = None


def setupMainWindow():
    global root, listbox

    root = tk.Tk()
    root.title("Pacer Game")
    root.geometry("400x300")

    buttonFrame = tk.Frame(root)
    buttonFrame.pack(fill=tk.X)

    addBtn = tk.Button(buttonFrame, text="Add", command=showNewItemDialog)
    addBtn.pack(side=tk.LEFT, padx=10, pady=10)

    listFrame = tk.Frame(root)
    listFrame.pack(fill=tk.BOTH, expand=True)

    scrollbar = tk.Scrollbar(listFrame, orient=tk.VERTICAL)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    listbox = tk.Listbox(listFrame, yscrollcommand=scrollbar.set, width=20, height=10)
    scrollbar.config(command=listbox.yview)
    listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)


def setupDialog():
    global dialog

    dialog = tk.Toplevel(root)
    dialog.title("Add item")
    dialog.geometry("300x200")
    dialog.withdraw()
    # dialog.overrideredirect(True)
    dialog.protocol("WM_DELETE_WINDOW", dialog.withdraw)

    nameEntry = tk.Entry(dialog)
    nameEntry.pack(padx=10, pady=10)


def showItems():
    global listbox

    for item in lst:
        listbox.insert(tk.END, item)


def start():
    global root
    root.mainloop()


def showNewItemDialog():
    global dialog

    # dialog.deiconify()
    
    ask_for_item(root, "Enter value:")


def ask_for_item(parent, prompt="Enter value:"):
    result = None

    dialog = tk.Toplevel(parent)
    dialog.title("Add Item")
    dialog.geometry("300x120")
    dialog.resizable(False, False)

    # Disable minimize/maximize (Windows only)
    try:
        import ctypes

        hwnd = dialog.winfo_id()
        GWL_STYLE = -16
        WS_MINIMIZEBOX = 0x00020000
        WS_MAXIMIZEBOX = 0x00010000
        style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_STYLE)
        style &= ~WS_MINIMIZEBOX & ~WS_MAXIMIZEBOX
        ctypes.windll.user32.SetWindowLongW(hwnd, GWL_STYLE, style)
        ctypes.windll.user32.SetWindowPos(
            hwnd, None, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0020 | 0x0040
        )  # SWP_FRAMECHANGED
    except:
        pass  # Not on Windows or failed — skip

    # Center on screen
    dialog.update_idletasks()
    x = (dialog.winfo_screenwidth() - 300) // 2
    y = (dialog.winfo_screenheight() - 120) // 2
    dialog.geometry(f"+{x}+{y}")

    dialog.transient(parent)
    dialog.grab_set()

    tk.Label(dialog, text=prompt).pack(padx=10, pady=(10, 5))
    entry = tk.Entry(dialog)
    entry.pack(padx=10, pady=5)
    entry.focus()

    def on_add():
        nonlocal result
        result = entry.get()
        dialog.destroy()

    def on_cancel():
        dialog.destroy()

    button_frame = tk.Frame(dialog)
    button_frame.pack(pady=10)
    tk.Button(button_frame, text="Add", width=10, command=on_add).pack(
        side=tk.LEFT, padx=5
    )
    tk.Button(button_frame, text="Cancel", width=10, command=on_cancel).pack(
        side=tk.LEFT, padx=5
    )

    parent.wait_window(dialog)
    return result


setupMainWindow()
setupDialog()
showItems()
start()
