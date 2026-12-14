import json, math, os, shutil, tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

DATA_FILE, IMAGES_DIR = "remotes_data.json", "remote_images"
os.makedirs(IMAGES_DIR, exist_ok=True)


def load_data():
  return (
      json.load(open(DATA_FILE, "r", encoding="utf-8"))
      if os.path.exists(DATA_FILE)
      else []
  )


def save_data():
  json.dump(
      remotes_list,
      open(DATA_FILE, "w", encoding="utf-8"),
      ensure_ascii=False,
      indent=4,
  )


remotes_list = load_data()
selected_img = ""
current_preview_img = [None]
current_preview_title = [""]


def format_item(it):
  pwr = it.get("power", "").upper()
  pwr_txt = f"  |  POWER CODE: {pwr}" if pwr else ""
  return f"{it['tv'].upper()}  |  CODE: {it['code'].upper()}{pwr_txt}"


def pick_img():
  global selected_img
  p = filedialog.askopenfilename(
      title="Select Remote Image",
      filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp")],
  )
  if p:
    selected_img = p
    lbl_img_st.config(text="✅ Selected: " + os.path.basename(p), fg="#27ae60")


def add_item():
  global selected_img
  tv = ent_tv.get().strip().upper()
  code = ent_code.get().strip().upper()
  pwr = ent_power.get().strip().upper()
  if not tv or not code:
    return messagebox.showwarning(
        "Warning", "Please enter both Model and Remote Code."
    )
  saved_img = ""
  if selected_img and os.path.exists(selected_img):
    ext = os.path.splitext(selected_img)[1]
    saved_img = os.path.join(
        IMAGES_DIR,
        f"{tv}_{code}_{os.urandom(2).hex()}{ext}".replace(" ", "_").replace(
            "/", "-"
        ),
    )
    shutil.copy(selected_img, saved_img)

  remotes_list.append({"tv": tv, "code": code, "power": pwr, "image": saved_img})
  save_data()
  ent_tv.delete(0, tk.END)
  ent_code.delete(0, tk.END)
  ent_power.delete(0, tk.END)
  selected_img = ""
  lbl_img_st.config(text="No image selected", fg="#555555")
  refresh_list(ent_search.get())
  messagebox.showinfo("Success", "Remote saved successfully!")


def refresh_list(q=""):
  listbox.delete(0, tk.END)
  q = q.strip().lower()
  if not q:
    return
  for it in remotes_list:
    txt = format_item(it)
    if q in txt.lower():
      listbox.insert(tk.END, txt)
def show_preview(item):
  pwr = item.get("power", "").upper() or "---"
  lbl_info.config(
      text=(
          f"MODEL: {item['tv'].upper()}\nREMOTE CODE:"
          f" {item['code'].upper()}\nPOWER CODE: {pwr}"
      )
  )
  if item["image"] and os.path.exists(item["image"]):
    img = Image.open(item["image"])
    img.thumbnail((230, 300))
    photo = ImageTk.PhotoImage(img)
    lbl_prev.config(image=photo, text="", cursor="hand2")
    lbl_prev.image = photo
    current_preview_img[0] = item["image"]
    current_preview_title[0] = (
        f"{item['tv'].upper()} | CODE: {item['code'].upper()}"
    )
  else:
    lbl_prev.config(
        image="", text="No image available for this remote", cursor=""
    )
    current_preview_img[0] = None


def on_select(e=None):
  sel = listbox.curselection()
  if not sel:
    return
  txt = listbox.get(sel[0])
  for it in remotes_list:
    if format_item(it) == txt:
      show_preview(it)
      break


def open_zoom_window(event=None):
  img_path = current_preview_img[0]
  if not img_path or not os.path.exists(img_path):
    return

  z_win = tk.Toplevel(root)
  z_win.title(f"ZOOM - {current_preview_title[0]}")
  z_win.geometry("540x740")
  z_win.configure(
      bg="#000000", highlightbackground="#f1c40f", highlightthickness=2
  )

  top_bar = tk.Frame(z_win, bg="#000000", pady=6)
  top_bar.pack(fill=tk.X)
  tk.Label(
      top_bar,
      text=f"{current_preview_title[0]}  (Scroll to Zoom at Cursor • Drag to Move)",
      font=("Segoe UI", 9, "bold"),
      bg="#000000",
      fg="#f1c40f",
  ).pack(side=tk.LEFT, padx=10)

  orig_img = Image.open(img_path)
  init_scale = min(480 / orig_img.width, 640 / orig_img.height)
  state = {
      "scale": init_scale,
      "x": (520 - orig_img.width * init_scale) / 2,
      "y": (670 - orig_img.height * init_scale) / 2,
      "drag_x": 0,
      "drag_y": 0,
  }

  canvas = tk.Canvas(z_win, bg="white", highlightthickness=0, cursor="fleur")
  canvas.pack(fill=tk.BOTH, expand=True, padx=6, pady=(0, 6))

  def render_zoom():
    new_w = max(50, int(orig_img.width * state["scale"]))
    new_h = max(80, int(orig_img.height * state["scale"]))
    resized = orig_img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    tk_img = ImageTk.PhotoImage(resized)
    canvas.delete("all")
    canvas.create_image(state["x"], state["y"], image=tk_img, anchor="nw")
    canvas.image = tk_img

  def apply_zoom(factor, cx, cy):
    old_scale = state["scale"]
    new_scale = max(0.2, min(6.0, old_scale * factor))
    actual_factor = new_scale / old_scale
    state["x"] = cx - (cx - state["x"]) * actual_factor
    state["y"] = cy - (cy - state["y"]) * actual_factor
    state["scale"] = new_scale
    render_zoom()

  def on_wheel(e):
    factor = 1.2 if e.delta > 0 else (1 / 1.2)
    apply_zoom(factor, e.x, e.y)

  def start_drag(e):
    state["drag_x"], state["drag_y"] = e.x, e.y

  def do_drag(e):
    state["x"] += e.x - state["drag_x"]
    state["y"] += e.y - state["drag_y"]
    state["drag_x"], state["drag_y"] = e.x, e.y
    render_zoom()

  tk.Button(
      top_bar,
      text="➕",
      command=lambda: apply_zoom(
          1.25, canvas.winfo_width() / 2, canvas.winfo_height() / 2
      ),
      bg="#27ae60",
      fg="white",
      font=("Segoe UI", 10, "bold"),
      width=3,
  ).pack(side=tk.RIGHT, padx=3)
  tk.Button(
      top_bar,
      text="➖",
      command=lambda: apply_zoom(
          1 / 1.25, canvas.winfo_width() / 2, canvas.winfo_height() / 2
      ),
      bg="#e74c3c",
      fg="white",
      font=("Segoe UI", 10, "bold"),
      width=3,
  ).pack(side=tk.RIGHT, padx=3)

  render_zoom()
  canvas.bind("<MouseWheel>", on_wheel)
  canvas.bind("<ButtonPress-1>", start_drag)
  canvas.bind("<B1-Motion>", do_drag)


def edit_item():
  sel = listbox.curselection()
  if not sel:
    return messagebox.showwarning(
        "Warning", "Please select a remote from the list to edit."
    )
  txt = listbox.get(sel[0])
  idx = next(
      (i for i, it in enumerate(remotes_list) if format_item(it) == txt),
      -1,
  )
  if idx == -1:
    return
  cur = remotes_list[idx]
  new_img = [cur["image"]]
  win = tk.Toplevel(root)
  win.title("EDIT REMOTE - SERVISAT")
  win.geometry("350x330")
  win.configure(
      bg="#e8ecef", highlightbackground="black", highlightthickness=3
  )
  win.grab_set()
  tk.Label(
      win,
      text="Edit Remote Details",
      font=("Segoe UI", 13, "bold"),
      bg="#e8ecef",
  ).pack(pady=10)
  tk.Label(win, text="Model:", font=("Segoe UI", 10), bg="#e8ecef").pack(
      anchor="w", padx=20
  )
  e_tv = tk.Entry(
      win,
      font=("Segoe UI", 11),
      highlightbackground="black",
      highlightthickness=1,
  )
  e_tv.insert(0, cur["tv"])
  e_tv.pack(fill=tk.X, padx=20, pady=3)
  tk.Label(win, text="Remote Code:", font=("Segoe UI", 10), bg="#e8ecef").pack(
      anchor="w", padx=20
  )
  e_cd = tk.Entry(
      win,
      font=("Segoe UI", 11),
      highlightbackground="black",
      highlightthickness=1,
  )
  e_cd.insert(0, cur["code"])
  e_cd.pack(fill=tk.X, padx=20, pady=3)
  tk.Label(win, text="POWER CODE:", font=("Segoe UI", 10), bg="#e8ecef").pack(
      anchor="w", padx=20
  )
  e_pw = tk.Entry(
      win,
      font=("Segoe UI", 11),
      highlightbackground="black",
      highlightthickness=1,
  )
  e_pw.insert(0, cur.get("power", ""))
  e_pw.pack(fill=tk.X, padx=20, pady=3)

  def chg_img():
    p = filedialog.askopenfilename(
        title="Select New Remote Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.webp")],
    )
    if p:
      new_img[0] = p
      btn_e_img.config(text="✅ New Image Selected", bg="#2980b9")

  btn_e_img = tk.Button(
      win,
      text="📷 Change Remote Image",
      command=chg_img,
      bg="#111111",
      fg="white",
      font=("Segoe UI", 10),
  )
  btn_e_img.pack(fill=tk.X, padx=20, pady=8)

  def save_ed():
    utv = e_tv.get().strip().upper()
    ucd = e_cd.get().strip().upper()
    upw = e_pw.get().strip().upper()
    if not utv or not ucd:
      return messagebox.showwarning(
          "Warning", "Please fill in both Model and Code.", parent=win
      )
    f_img = cur["image"]
    if new_img[0] != cur["image"] and os.path.exists(new_img[0]):
      ext = os.path.splitext(new_img[0])[1]
      f_img = os.path.join(
          IMAGES_DIR,
          f"{utv}_{ucd}_{os.urandom(2).hex()}{ext}".replace(" ", "_").replace(
              "/", "-"
          ),
      )
      shutil.copy(new_img[0], f_img)
    remotes_list[idx] = {"tv": utv, "code": ucd, "power": upw, "image": f_img}
    save_data()
    refresh_list(ent_search.get())
    show_preview(remotes_list[idx])
    win.destroy()
    messagebox.showinfo("Updated", "Remote updated successfully!")

  tk.Button(
      win,
      text="💾 Save Changes",
      command=save_ed,
      bg="#27ae60",
      fg="white",
      font=("Segoe UI", 11, "bold"),
  ).pack(fill=tk.X, padx=20, pady=5)


def delete_item():
  sel = listbox.curselection()
  if not sel:
    return messagebox.showwarning(
        "Warning", "Please select a remote from the list to delete."
    )
  txt = listbox.get(sel[0])
  if messagebox.askyesno(
      "Confirm Delete", "Are you sure you want to delete this remote?"
  ):
    for i, it in enumerate(remotes_list):
      if format_item(it) == txt:
        remotes_list.pop(i)
        save_data()
        refresh_list(ent_search.get())
        lbl_prev.config(
            image="", text="Remote Image Preview\n(Click image to Zoom)"
        )
        lbl_info.config(text="Search a remote to view details")
        current_preview_img[0] = None
        break
root = tk.Tk()
root.title("FIND REMOTE BY SERVISAT")
root.geometry("760x650")
root.configure(bg="#000000")
main_container = tk.Frame(root, bg="#e8ecef")
main_container.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)

header = tk.Frame(main_container, bg="#000000", pady=10)
header.pack(fill=tk.X)
title_box = tk.Frame(header, bg="#000000")
title_box.pack()

flag_left = tk.Canvas(
    title_box, width=44, height=30, bg="#000000", highlightthickness=0
)
flag_left.pack(side=tk.LEFT, padx=(0, 12))
tk.Label(
    title_box,
    text="FIND REMOTE BY SERVISAT",
    font=("Segoe UI", 18, "bold"),
    bg="#000000",
    fg="#f1c40f",
).pack(side=tk.LEFT)
flag_right = tk.Canvas(
    title_box, width=44, height=30, bg="#000000", highlightthickness=0
)
flag_right.pack(side=tk.LEFT, padx=(12, 0))

wave_phase = 0.0


def draw_algerian_flag(canvas, phase, mirror=False):
  canvas.delete("all")
  w, h = 38, 24
  for x in range(w):
    calc_x = (w - 1 - x) if mirror else x
    dy = math.sin((calc_x / 6.0) - phase) * 2.2
    color = (
        ("#006233" if x < w // 2 else "#FFFFFF")
        if not mirror
        else ("#FFFFFF" if x < w // 2 else "#006233")
    )
    canvas.create_line(x + 3, 3 + dy, x + 3, 3 + h + dy, fill=color)
  mid_calc = (w // 2) if not mirror else (w - 1 - (w // 2))
  cy = 3 + (h / 2) + math.sin((mid_calc / 6.0) - phase) * 2.2
  cx = 3 + (w // 2)
  canvas.create_oval(
      cx - 6, cy - 6, cx + 6, cy + 6, fill="#D21034", outline=""
  )
  if not mirror:
    canvas.create_oval(
        cx - 3.5, cy - 4.8, cx + 6.5, cy + 4.8, fill="#FFFFFF", outline=""
    )
    canvas.create_text(
        cx + 2.5, cy, text="★", fill="#D21034", font=("Arial", 7, "bold")
    )
  else:
    canvas.create_oval(
        cx - 6.5, cy - 4.8, cx + 3.5, cy + 4.8, fill="#FFFFFF", outline=""
    )
    canvas.create_text(
        cx - 2.5, cy, text="★", fill="#D21034", font=("Arial", 7, "bold")
    )


def animate_flags():
  global wave_phase
  draw_algerian_flag(flag_left, wave_phase, mirror=False)
  draw_algerian_flag(flag_right, wave_phase, mirror=True)
  wave_phase += 0.25
  root.after(45, animate_flags)


animate_flags()

body = tk.Frame(main_container, bg="#e8ecef")
body.pack(fill=tk.BOTH, expand=True)
lf_controls = tk.Frame(body, bg="#e8ecef")
lf_controls.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=10)

tk.Label(
    lf_controls,
    text="Quick Search (Type Model, Code or Power Code):",
    font=("Segoe UI", 11, "bold"),
    bg="#e8ecef",
).pack(anchor="w")
ent_search = tk.Entry(
    lf_controls,
    font=("Segoe UI", 11),
    highlightbackground="#000000",
    highlightthickness=1,
    bd=1,
)
ent_search.pack(fill=tk.X, pady=3)
ent_search.bind("<KeyRelease>", lambda e: refresh_list(ent_search.get()))

listbox = tk.Listbox(
    lf_controls,
    font=("Segoe UI", 11),
    height=6,
    highlightbackground="#000000",
    highlightthickness=2,
    selectbackground="#000000",
    selectforeground="#f1c40f",
)
listbox.pack(fill=tk.BOTH, expand=True, pady=4)
listbox.bind("<<ListboxSelect>>", on_select)

af = tk.Frame(lf_controls, bg="#e8ecef")
af.pack(fill=tk.X, pady=(2, 6))
tk.Button(
    af,
    text="✏️ Edit Selected",
    command=edit_item,
    bg="#f39c12",
    fg="black",
    font=("Segoe UI", 10, "bold"),
    bd=1,
    relief="solid",
).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
tk.Button(
    af,
    text="🗑️ Delete Selected",
    command=delete_item,
    bg="#e74c3c",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    bd=1,
    relief="solid",
).pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))

tk.Frame(lf_controls, height=2, bg="#000000").pack(fill=tk.X, pady=5)
tk.Label(
    lf_controls,
    text="Add New Remote",
    font=("Segoe UI", 12, "bold"),
    bg="#e8ecef",
).pack(anchor="w", pady=(2, 0))
tk.Label(
    lf_controls, text="Model:", font=("Segoe UI", 10, "bold"), bg="#e8ecef"
).pack(anchor="w", pady=(3, 0))
ent_tv = tk.Entry(
    lf_controls,
    font=("Segoe UI", 11),
    highlightbackground="#000000",
    highlightthickness=1,
    bd=1,
)
ent_tv.pack(fill=tk.X, pady=2)
tk.Label(
    lf_controls, text="Remote Code:", font=("Segoe UI", 10, "bold"), bg="#e8ecef"
).pack(anchor="w", pady=(3, 0))
ent_code = tk.Entry(
    lf_controls,
    font=("Segoe UI", 11),
    highlightbackground="#000000",
    highlightthickness=1,
    bd=1,
)
ent_code.pack(fill=tk.X, pady=2)
tk.Label(
    lf_controls, text="POWER CODE:", font=("Segoe UI", 10, "bold"), bg="#e8ecef"
).pack(anchor="w", pady=(3, 0))
ent_power = tk.Entry(
    lf_controls,
    font=("Segoe UI", 11),
    highlightbackground="#000000",
    highlightthickness=1,
    bd=1,
)
ent_power.pack(fill=tk.X, pady=2)

tk.Button(
    lf_controls,
    text="📷 Select Remote Image",
    command=pick_img,
    bg="#111111",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    bd=1,
    relief="solid",
).pack(fill=tk.X, pady=(6, 2))
lbl_img_st = tk.Label(
    lf_controls,
    text="No image selected",
    font=("Segoe UI", 9),
    bg="#e8ecef",
    fg="#555555",
)
lbl_img_st.pack(anchor="w")
tk.Button(
    lf_controls,
    text="💾 Save Remote",
    command=add_item,
    bg="#27ae60",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    bd=1,
    relief="solid",
).pack(fill=tk.X, pady=(4, 0))

rf_preview = tk.Frame(
    body,
    bg="white",
    highlightbackground="#000000",
    highlightthickness=3,
    width=280,
)
rf_preview.pack(side=tk.RIGHT, fill=tk.BOTH, padx=15, pady=10)
rf_preview.pack_propagate(False)
lbl_info = tk.Label(
    rf_preview,
    text="Search a remote to view details",
    font=("Segoe UI", 11, "bold"),
    bg="white",
    pady=10,
)
lbl_info.pack()
lbl_prev = tk.Label(
    rf_preview,
    text="Remote Image Preview\n(Click image to Zoom)",
    font=("Segoe UI", 10),
    bg="white",
    fg="#555555",
    highlightbackground="#000000",
    highlightthickness=1,
)
lbl_prev.pack(fill=tk.BOTH, expand=True, padx=15, pady=(5, 8))
lbl_prev.bind("<Button-1>", open_zoom_window)
tk.Button(
    rf_preview,
    text="🔍 Zoom Image",
    command=open_zoom_window,
    bg="#000000",
    fg="#f1c40f",
    font=("Segoe UI", 10, "bold"),
    bd=1,
    relief="solid",
    cursor="hand2",
).pack(fill=tk.X, padx=15, pady=(0, 12))

root.mainloop()
