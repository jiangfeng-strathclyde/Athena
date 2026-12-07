#!/usr/bin/env python3
"""Render two original, explicitly synthetic figure fixtures. Needs matplotlib."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import sys
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"svg.fonttype": "none", "pdf.fonttype": 42,
                         "font.family": "Arial", "font.size": 9,
                         "axes.spines.top": False, "axes.spines.right": False})
    data = list(csv.DictReader((HERE / "paired.csv").open(encoding="utf8")))
    baseline = [float(x["baseline"]) for x in data]
    candidate = [float(x["candidate"]) for x in data]
    delta = [b-a for a,b in zip(baseline,candidate)]
    mean, sd = statistics.mean(delta), statistics.stdev(delta)
    # Independent expected totals, before plotting.
    assert abs(mean - 8.5 / 6) < 1e-12
    assert sum(x < 0 for x in delta) == 1
    fig, (a,b) = plt.subplots(1,2,figsize=(7.2,2.7),layout="constrained")
    colors = ["#226E8F", "#B45C27"]
    for x,y in zip(baseline,candidate):
        a.plot([0,1],[x,y], color="#BFC8CB", lw=.9, zorder=1)
    a.scatter([0]*6, baseline, c=colors[0], s=23, label="Baseline", zorder=2)
    a.scatter([1]*6, candidate, c=colors[1], s=23, marker="s", label="Candidate", zorder=2)
    a.set(xticks=[0,1],xticklabels=["Baseline","Candidate"],
          ylabel="Response (%)",xlim=(-.25,1.25),ylim=(0,100))
    a.text(0,1.05,"a  Preserve paired units", transform=a.transAxes,weight="bold")
    for i,x in enumerate(delta):
        b.scatter(x,i,c=colors[1] if x<0 else colors[0],s=28,marker="s" if x<0 else "o")
    b.axvline(0,color="#7D888E",lw=.8)
    b.axvline(mean,color="#226E8F",ls="--",lw=1)
    b.set(yticks=range(6),yticklabels=[x["unit"] for x in data],
          xlabel="Candidate − baseline (percentage points)",
          ylabel="Paired unit",xlim=(-2,4),ylim=(-.6,5.6))
    b.text(0,1.05,"b  Expose effects and exceptions",transform=b.transAxes,weight="bold")
    b.text(.02,.02,f"Mean {mean:+.2f} pp\nSample SD {sd:.2f} pp",
           transform=b.transAxes,va="bottom",fontsize=8)
    for ext in ["svg","pdf","png"]:
        fig.savefig(args.output/f"paired.{ext}",dpi=180)
    plt.close(fig)
    (args.output/"paired-caption.txt").write_text(
        "Synthetic demonstration, not experimental evidence. Six paired units. "
        "Panel a retains pair identity. Panel b shows every within-unit difference, "
        "including one negative result. The dashed line is the descriptive mean, "
        "not a confidence limit. SD is the sample deviation of differences. "
        "Units are illustrative and do not establish population uncertainty.\n",encoding="utf8")

    nodes = [
        ("data","Synthetic data",15,67),
        ("split","Fixed split",43,67),
        ("fit","Fit candidate",73,67),
        ("control","Baseline",15,25),
        ("test","Held-out evaluation",43,25),
        ("compare","Paired differences",73,25),
    ]
    relations = [
        ("data","split","partition"),("split","fit","training only"),
        ("split","test","held-out only"),("fit","test","frozen model"),
        ("control","test","comparator"),("test","compare","paired outcomes"),
    ]
    graph = {"nodes":[{"id":k,"label":label} for k,label,_,_ in nodes],
             "edges":[{"from":a,"to":b,"relation":r} for a,b,r in relations]}
    fig,ax=plt.subplots(figsize=(8,3.5))
    fig.subplots_adjust(left=.02,right=.98,bottom=.06,top=.98)
    ax.set(xlim=(0,95),ylim=(0,95));ax.axis("off")
    points={k:(x,y) for k,_,x,y in nodes}
    for k,label,x,y in nodes:
        patch=FancyBboxPatch((x-11,y-7),22,14,boxstyle="round,pad=.4,rounding_size=2",
                            facecolor="#EDF4F5",edgecolor="#48616B",linewidth=1)
        patch.set_gid(f"shape-{k}");ax.add_patch(patch)
        t=ax.text(x,y,label,ha="center",va="center",fontsize=8)
        t.set_gid(f"text-{k}")
    # Explicit paths make the feedback-like geometry reproducible.
    geometry=[
        ((26,67),(32,67)), ((54,67),(62,67)),
        ((43,60),(43,32)), ((73,60),(51,32)),
        ((26,25),(32,25)), ((54,25),(62,25)),
    ]
    for i,((start,end),(source,target,relation)) in enumerate(zip(geometry,relations)):
        arrow=FancyArrowPatch(start,end,arrowstyle="-|>",mutation_scale=11,
                              color="#48616B",linewidth=1)
        arrow.set_gid(f"edge-{i}");ax.add_patch(arrow)
        mx,my=(start[0]+end[0])/2,(start[1]+end[1])/2
        if i in [0,1,4,5]:
            ax.text(mx,my+9,relation,ha="center",fontsize=7,color="#34434B")
        elif i==2:
            ax.text(mx-2,my,relation,ha="right",fontsize=7)
        else:
            ax.text(mx+4,my,relation,ha="left",fontsize=7)
    ax.text(2,90,"Synthetic workflow • editable text and geometry",fontsize=9,weight="bold")
    fig.savefig(args.output/"workflow.svg")
    fig.savefig(args.output/"workflow.png",dpi=160)
    fig.savefig(args.output/"workflow.pdf")
    plt.close(fig)
    path=args.output/"workflow.svg"
    root=ET.fromstring(path.read_text("utf8"))
    parents={c:p for p in root.iter() for c in p}
    byid={x.get("id"):x for x in root.iter() if x.get("id")}
    for k,_,_,_ in nodes:
        shape,text=byid[f"shape-{k}"],byid[f"text-{k}"]
        parent=parents[shape]
        group=ET.SubElement(parent,"{"+SVG+"}g",{"data-node-id":k,"id":f"node-{k}"})
        parent.remove(shape);parents[text].remove(text)
        group.extend([shape,text])
    for i,(a,b,r) in enumerate(relations):
        byid[f"edge-{i}"].attrib.update({"data-from":a,"data-to":b,"data-relation":r})
    # Matplotlib's inline CSS covers only stroke join/cap defaults.
    # Inline those declarations and remove style nodes for the standalone checker.
    for e in list(root.iter()):
        if e.tag == "{"+SVG+"}text":
            for declaration in e.get("style", "").split(";"):
                key, sep, value = declaration.partition(":")
                if sep and key.strip() in ("font-size", "font-family", "font-weight", "text-anchor"):
                    e.set(key.strip(), value.strip().strip("'"))
        if e.tag in ["{"+SVG+"}path", "{"+SVG+"}rect", "{"+SVG+"}line"]:
            e.set("stroke-linejoin", "round")
            e.set("stroke-linecap", "butt")
        if e.tag=="{"+SVG+"}style":
            parents[e].remove(e)
    path.write_text(ET.tostring(root,encoding="unicode"),encoding="utf8")
    graph_path=args.output/"workflow.json"
    graph_path.write_text(json.dumps(graph,indent=2),encoding="utf8")
    command=[sys.executable,str(ROOT/"skills/figure-spec/scripts/audit_svg.py"),
             str(path),"--expected",str(graph_path),"--vector-only"]
    checked=subprocess.run(command,check=True,capture_output=True,text=True)
    (args.output/"workflow-audit.json").write_text(checked.stdout,encoding="utf8")
    versions={"matplotlib":matplotlib.__version__,"synthetic":True,"pairs":6,
              "mean_difference_pp":mean,"sample_sd_pp":sd,
              "source_sha256":hashlib.sha256((HERE/"paired.csv").read_bytes()).hexdigest()}
    (args.output/"verification.json").write_text(json.dumps(versions,indent=2),encoding="utf8")
    print(json.dumps(versions))


if __name__=="__main__":
    main()
