import tkinter as tk
from tkinter import ttk

OPTIONS = {
    "A concise description": "A blue circle, a red triangle, and a green square are arranged from left to right.",
    "A vague description": "A few colourful shapes are shown.",
    "A decorative description": "A beautiful and attractive composition of colourful geometric objects."
}
CHECKS = [
    ("Identifies the main objects", ["circle","triangle","square"]),
    ("Mentions meaningful visual attributes", ["blue","red","green"]),
    ("Explains the arrangement or relationship", ["left to right","beside","next to"]),
    ("Avoids subjective or decorative wording", ["beautiful","attractive","lovely"])
]
class App:
    def __init__(self,root):
        self.root=root; root.title("Alt Description Checklist Lab"); root.geometry("790x600")
        ttk.Label(root,text="Alt Description Checklist Lab",font=("Segoe UI",19,"bold")).pack(anchor="w",padx=20,pady=16)
        body=ttk.Frame(root,padding=18); body.pack(fill="both",expand=True)
        art=ttk.LabelFrame(body,text="Sample illustration",padding=12); art.pack(fill="x")
        c=tk.Canvas(art,height=120,bg="white",highlightthickness=0); c.pack(fill="x")
        c.create_oval(100,25,175,100,fill="#2563eb",outline="")
        c.create_polygon(300,100,340,25,380,100,fill="#dc2626",outline="")
        c.create_rectangle(500,25,575,100,fill="#16a34a",outline="")
        self.choice=tk.StringVar(value="A concise description")
        opts=ttk.LabelFrame(body,text="Description options",padding=10); opts.pack(fill="x",pady=12)
        for name in OPTIONS: ttk.Radiobutton(opts,text=name,variable=self.choice,value=name).pack(anchor="w",pady=2)
        ttk.Button(body,text="Evaluate description",command=self.evaluate).pack(anchor="w")
        self.feedback=tk.Text(body,height=9,wrap="word",font=("Segoe UI",10)); self.feedback.pack(fill="both",expand=True,pady=10)
        self.evaluate()
    def evaluate(self):
        text=OPTIONS[self.choice.get()].lower(); passed=[]; missed=[]
        for label,terms in CHECKS:
            bad=terms[-1] if label.startswith("Avoids") else None
            ok=(not any(w in text for w in terms)) if bad else any(w in text for w in terms)
            (passed if ok else missed).append(label)
        self.feedback.delete("1.0","end")
        self.feedback.insert("end","Checklist feedback\\n\\n")
        for item in passed: self.feedback.insert("end","✓ "+item+"\\n")
        for item in missed: self.feedback.insert("end","• Improve: "+item+"\\n")
        self.feedback.insert("end",f"\\nChecklist score: {len(passed)}/{len(CHECKS)}")
if __name__=="__main__":
    root=tk.Tk(); App(root); root.mainloop()
