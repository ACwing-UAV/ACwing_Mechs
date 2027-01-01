"""STEP with colours -> npz of coloured meshes in board coordinates, without the bare board."""
import sys, json, numpy as np
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorType
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_SOLID, TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.TopLoc import TopLoc_Location
src,out=sys.argv[1:3]
doc=TDocStd_Document(TCollection_ExtendedString("x")); r=STEPCAFControl_Reader(); r.SetColorMode(True); r.SetNameMode(True); r.ReadFile(src); r.Transfer(doc)
S=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); C=XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
def name(l):
    n=TDataStd_Name()
    return n.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),n) else ""
def col(x):
    c=Quantity_Color()
    for t in (XCAFDoc_ColorType.XCAFDoc_ColorSurf,XCAFDoc_ColorType.XCAFDoc_ColorGen):
        if (C.GetColor_s(x,t,c) if isinstance(x,TDF_Label) else C.GetColor(x,t,c)): return (round(c.Red(),3),round(c.Green(),3),round(c.Blue(),3))
out_=[]
def mesh(shape,color,nm,at):
    at=at.Transformation()
    BRepMesh_IncrementalMesh(shape,.03,False,.35)
    groups={}
    e=TopExp_Explorer(shape,TopAbs_FACE)
    while e.More():
        f=TopoDS.Face_s(e.Current()); loc=TopLoc_Location(); t=BRep_Tool.Triangulation_s(f,loc); c=col(f) or color or (.5,.5,.5)
        if t:
            tr=loc.Transformation(); g=groups.setdefault(c,[[],[]]); b=len(g[0])
            for i in range(1,t.NbNodes()+1):
                p=t.Node(i).Transformed(tr).Transformed(at); g[0].append((p.X(),p.Y(),p.Z()))
            for i in range(1,t.NbTriangles()+1):
                a,d,h=t.Triangle(i).Get()
                g[1].append((b+a-1,b+d-1,b+h-1) if f.Orientation()!=TopAbs_REVERSED else (b+a-1,b+h-1,b+d-1))
        e.Next()
    for c,(v,k) in groups.items(): out_.append((nm,c,np.array(v,float),np.array(k,int)))
def walk(l,loc,color,path):
    c=col(l) or color
    if S.IsReference_s(l):
        t=TDF_Label(); S.GetReferredShape_s(l,t); walk(t,loc.Multiplied(S.GetLocation_s(l)),c,path+[name(l)]); return
    if S.IsAssembly_s(l):
        q=TDF_LabelSequence(); S.GetComponents_s(l,q)
        for i in range(1,q.Length()+1): walk(q.Value(i),loc,c,path+[name(l)])
        return
    sh=S.GetShape_s(l)
    # colours of subshapes
    q=TDF_LabelSequence(); S.GetSubShapes_s(l,q); 
    e=TopExp_Explorer(sh,TopAbs_SOLID); n=0
    while e.More():
        s=e.Current(); mesh(s,col(s) or c,"/".join(path+[name(l)])+"#%d"%n,loc); n+=1; e.Next()
    if not n: mesh(sh,c,"/".join(path+[name(l)]),loc)
q=TDF_LabelSequence(); S.GetFreeShapes(q)
for i in range(1,q.Length()+1): walk(q.Value(i),TopLoc_Location(),None,[])
big=max(out_,key=lambda o:np.prod(np.ptp(o[2],0)[:2])); lo,hi=big[2].min(0),big[2].max(0)
print(src.split("/")[-1],len(out_),"board:",big[0][-50:],lo.round(2),hi.round(2),big[1])
cx,cy,z0=(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]; T=hi[2]-lo[2]
keep=[o for o in out_ if o[0]!=big[0]]
import collections; print(collections.Counter(o[1] for o in keep).most_common(24))
np.savez_compressed(out,meta=json.dumps([[o[0],o[1]] for o in keep]),thick=T,**{f"v{i}":o[2]-(cx,cy,z0) for i,o in enumerate(keep)},**{f"f{i}":o[3] for i,o in enumerate(keep)})
