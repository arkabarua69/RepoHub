import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
from backend import search_github  # Your backend.py
import os, sys

# ================= CONFIG =================
BG_COLOR = "#000000"
CARD_COLOR = "#000000"
LIGHT_TEXT = "#FFFFFF"
ACCENT_COLOR = "#9661C1"
SELECTION_COLOR = "#4e7177"
BUTTON_COLOR = "#4e7177"
FONT_FAMILY = "Verdana"


# ================= FUNCTIONS =================
def update_tree():
    query = search_var.get().strip()
    if not query:
        messagebox.showwarning("Warning", "Please enter a search term")
        return
    clear_tree()
    results, corrected_query, original_query = search_github(query)
    if original_query.lower() != corrected_query.lower():
        messagebox.showinfo(
            "Autocorrected Search",
            f"Couldn't find results for '{original_query}'. Showing results for '{corrected_query}'",
        )
    if not results:
        messagebox.showinfo("Info", "No results found or GitHub API limit reached.")
        return
    for r in results:
        tree.insert(
            "",
            "end",
            values=(r["name"], r["author"], r["stars"], r["description"], r["link"]),
        )


def clear_tree():
    search_var.set("")
    for row in tree.get_children():
        tree.delete(row)


def open_link(event):
    selected_item = tree.selection()
    if selected_item:
        url = tree.item(selected_item)["values"][4]
        webbrowser.open(url)


# ================= GUI =================
root = tk.Tk()
root.title("RepoHub - GitHub Repository Search")
root.geometry("950x600")
root.configure(bg=BG_COLOR)

# ---------------- Set App Icon (FOR EXE) ----------------
# Use a proper .ico file for PyInstaller, not PNG
# Make sure RepoHub.ico is in the same folder as main.py
try:
    root.iconbitmap("RepoHub.ico")
except Exception as e:
    print(f"Failed to load icon: {e}")

search_var = tk.StringVar()

# --- Header ---
header_frame = tk.Frame(root, bg=CARD_COLOR, padx=10, pady=10)
header_frame.pack(fill="x")
tk.Label(
    header_frame,
    text="RepoHub Explorer",
    bg=CARD_COLOR,
    fg=ACCENT_COLOR,
    font=(FONT_FAMILY, 24, "bold"),
).pack(side="left", padx=10)
tk.Label(
    header_frame,
    text="Find the most popular GitHub Repositories",
    bg=CARD_COLOR,
    fg=LIGHT_TEXT,
    font=(FONT_FAMILY, 12, "italic"),
).pack(side="right", padx=10)

# --- Search Frame ---
search_frame = tk.Frame(root, bg=BG_COLOR)
search_frame.pack(pady=15, padx=10, fill="x")
tk.Label(
    search_frame,
    text="Search Keywords:",
    bg=BG_COLOR,
    fg=LIGHT_TEXT,
    font=(FONT_FAMILY, 14),
).pack(side="left", padx=(0, 5))
search_entry = tk.Entry(
    search_frame,
    textvariable=search_var,
    width=45,
    font=(FONT_FAMILY, 12),
    bg=CARD_COLOR,
    fg=LIGHT_TEXT,
    insertbackground=LIGHT_TEXT,
    bd=1,
    relief="solid",
    highlightthickness=1,
    highlightbackground=ACCENT_COLOR,
)
search_entry.pack(side="left", padx=5, ipady=4)
search_entry.focus()
tk.Button(
    search_frame,
    text="Search",
    command=update_tree,
    bg=ACCENT_COLOR,
    fg=BG_COLOR,
    font=(FONT_FAMILY, 12, "bold"),
    bd=0,
    relief="flat",
    activebackground=SELECTION_COLOR,
).pack(side="left", padx=10, ipadx=10)
tk.Button(
    search_frame,
    text="Clear",
    command=clear_tree,
    bg="#FF0000",
    fg=LIGHT_TEXT,
    font=(FONT_FAMILY, 12, "bold"),
    bd=0,
    relief="flat",
    activebackground=ACCENT_COLOR,
).pack(side="left", padx=5, ipadx=10)

# --- Treeview Section ---
list_container_frame = tk.Frame(root, bg=BG_COLOR)
list_container_frame.pack(expand=True, fill="both", padx=10, pady=(0, 10))

tree_style = ttk.Style()
tree_style.theme_use("clam")
tree_style.configure(
    "Treeview",
    background=CARD_COLOR,
    foreground=LIGHT_TEXT,
    fieldbackground=CARD_COLOR,
    rowheight=25,
    borderwidth=0,
    font=(FONT_FAMILY, 10),
)
tree_style.configure(
    "Treeview.Heading",
    font=(FONT_FAMILY, 11, "bold"),
    background=ACCENT_COLOR,
    foreground=BG_COLOR,
    relief="flat",
)
tree_style.map("Treeview", background=[("selected", SELECTION_COLOR)])

columns = ("Name", "Author", "Stars", "Description", "Link")
tree = ttk.Treeview(
    list_container_frame, columns=columns, show="headings", selectmode="browse"
)
for col in columns:
    tree.heading(col, text=col)
    if col == "Description":
        tree.column(col, width=350, anchor="w")
    elif col == "Stars":
        tree.column(col, width=80, anchor="center")
    elif col == "Link":
        tree.column(col, width=10, stretch=tk.NO)
    else:
        tree.column(col, width=150, anchor="w")

scrollbar = ttk.Scrollbar(list_container_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
tree.pack(side="left", expand=True, fill="both")
tree.bind("<Double-1>", open_link)

# --- Footer ---
footer_frame = tk.Frame(root, bg=CARD_COLOR, padx=10, pady=5)
footer_frame.pack(side="bottom", fill="x")
tk.Label(
    footer_frame,
    text="© 2025 Mac GunJon. RepoHub ",
    bg=CARD_COLOR,
    fg="#00EAFF",
    font=(FONT_FAMILY, 9),
).pack(side="left", padx=10)
tk.Label(
    footer_frame,
    text="Search powered by GitHub API. All results sorted by Stars.",
    bg=CARD_COLOR,
    fg="#999999",
    font=(FONT_FAMILY, 9, "italic"),
).pack(side="right", padx=10)

root.mainloop()
