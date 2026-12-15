import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
st.set_page_config(page_title="Vascular Registry",page_icon="🩺",layout="wide")
USERS={"doctor.demo":("demo1234","Doctor"),"nurse.demo":("demo1234","Nurse"),"exec.demo":("demo1234","Executive"),"admin.demo":("demo1234","Registry Admin")}
if "auth" not in st.session_state: st.session_state.auth=False
if "page" not in st.session_state: st.session_state.page="Dashboard"
if "records" not in st.session_state:
 st.session_state.records=pd.DataFrame([
 {"Case ID":"PT-DEMO-001","Patient label":"Demo Patient 001","Procedure":"EVAR standard","Date":"2026-11-15","Status":"Follow-up","Age":72,"Sex":"Male","Indication":"Elective AAA","AAA diameter (mm)":58,"Technical success":"Yes","Endoleak":"None","Reintervention":"No","Last follow-up":"2026-12-01","Notes":"Synthetic demo"},
 {"Case ID":"PT-DEMO-002","Patient label":"Demo Patient 002","Procedure":"PMEG","Date":"2026-11-20","Status":"Review required","Age":68,"Sex":"Female","Indication":"Complex AAA","AAA diameter (mm)":64,"Technical success":"Yes","Endoleak":"Type II","Reintervention":"No","Last follow-up":"2026-12-05","Notes":"Synthetic demo"},
 {"Case ID":"PT-DEMO-003","Patient label":"Demo Patient 003","Procedure":"FEVAR / BEVAR","Date":"2026-12-02","Status":"Follow-up","Age":75,"Sex":"Male","Indication":"Juxtarenal AAA","AAA diameter (mm)":61,"Technical success":"Yes","Endoleak":"None","Reintervention":"No","Last follow-up":"2026-12-10","Notes":"Synthetic demo"}])
def login():
 st.markdown("""<div style="background:#102a43;padding:28px;border-radius:15px;color:white"><small>VASCULAR REGISTRY</small><h1>ระบบทะเบียนการผ่าตัด<br>และติดตามผลผู้ป่วย</h1><p>Clinical Follow-up & Imaging Timeline · EVAR / Complex EVAR / PMEG</p></div>""",unsafe_allow_html=True)
 a,b=st.columns(2)
 with a:
  st.subheader("เข้าสู่ระบบ")
  country=st.selectbox("ประเทศ",["Thailand","Other"])
  hospital=st.selectbox("โรงพยาบาล",["Demo Vascular Center","Participating Hospital A","Participating Hospital B"])
  with st.form("login"):
   username=st.text_input("Username",placeholder="doctor.demo");password=st.text_input("Password",type="password")
   ok=st.form_submit_button("เข้าสู่ Dashboard",type="primary",use_container_width=True)
  if ok:
   if username in USERS and USERS[username][0]==password:
    st.session_state.auth=True;st.session_state.user=username;st.session_state.role=USERS[username][1];st.session_state.hospital=hospital;st.rerun()
   else: st.error("Username หรือ Password ไม่ถูกต้อง")
  st.info("Demo accounts: doctor.demo / nurse.demo / exec.demo / admin.demo\nPassword: demo1234")
 with b:
  st.markdown("### Registry workspace")
  st.write("✓ Unified patient & procedure records");st.write("✓ Follow-up and imaging timeline");st.write("✓ Research-ready analytics");st.write("✓ Role-based views")
  st.warning("ข้อมูลทั้งหมดเป็นข้อมูลสมมติ ห้ามใช้ในการดูแลผู้ป่วยจริง")
if not st.session_state.auth:
 login();st.stop()
st.sidebar.markdown("## 🩺 VASCULAR REGISTRY");st.caption("Multicenter Aortic Registry")
st.sidebar.write(f"User: {st.session_state.user}");st.sidebar.write(f"Role: {st.session_state.role}")
pages=["Dashboard","Patient Registry","Patient Detail","Procedure / Case Entry","Follow-up & Outcomes","Data Analytics"]
for p in pages:
 if st.sidebar.button(p,use_container_width=True):
  st.session_state.page=p;st.rerun()
if st.sidebar.button("Logout"): st.session_state.auth=False;st.rerun()
df=st.session_state.records.copy();page=st.session_state.page
st.caption(f"{st.session_state.hospital} · {page} · DEMO")
if page=="Dashboard":
 st.title("ภาพรวมการติดตามผู้ป่วย")
 c=st.columns(4);c[0].metric("ผู้ป่วยใน Registry",len(df));c[1].metric("หัตถการทั้งหมด",len(df));c[2].metric("ต้องทบทวน",int((df.Status=="Review required").sum()));c[3].metric("Reintervention",int((df.Reintervention=="Yes").sum()))
 l,r=st.columns(2)
 l.subheader("Procedure mix");l.plotly_chart(px.bar(df.Procedure.value_counts().rename_axis("Procedure").reset_index(name="Cases"),x="Procedure",y="Cases"),use_container_width=True)
 r.subheader("Patient status");r.plotly_chart(px.pie(df,names="Status",hole=.5),use_container_width=True)
 st.subheader("Recent registry activity");st.dataframe(df[["Case ID","Procedure","Date","Status","Endoleak"]],use_container_width=True,hide_index=True)
elif page=="Patient Registry":
 st.title("Patient Registry");q=st.text_input("ค้นหา Case ID / Patient label");proc=st.selectbox("Procedure",["ทั้งหมด"]+sorted(df.Procedure.unique()))
 view=df
 if q:view=view[view["Case ID"].str.contains(q,case=False)|view["Patient label"].str.contains(q,case=False)]
 if proc!="ทั้งหมด":view=view[view.Procedure==proc]
 st.dataframe(view[["Case ID","Patient label","Procedure","Date","Status"]],use_container_width=True,hide_index=True)
elif page=="Patient Detail":
 st.title("ข้อมูลผู้ป่วยรายบุคคล");cid=st.selectbox("เลือก Case ID",df["Case ID"]);row=df[df["Case ID"]==cid].iloc[0]
 st.header(f"{row['Case ID']} · {row['Patient label']}")
 a,b,c=st.columns(3);a.metric("Procedure",row.Procedure);b.metric("Status",row.Status);c.metric("AAA diameter",str(row["AAA diameter (mm)"])+" mm")
 l,r=st.columns(2)
 l.subheader("Clinical overview")
 l.write(f"Indication: {row['Indication']}")
 l.write(f"Age / Sex: {row['Age']} / {row['Sex']}")
 l.write(f"Technical success: {row['Technical success']}")
 l.write(f"Endoleak: {row['Endoleak']}")
 r.subheader("Follow-up timeline")
 r.write(f"Procedure date: {row['Date']}")
 r.write(f"Last follow-up: {row['Last follow-up']}")
 r.write(f"Reintervention: {row['Reintervention']}")
 r.write(f"Notes: {row['Notes']}")
 st.warning("ใช้ label สมมติ ห้ามใส่ข้อมูลระบุตัวตนจริง")
elif page=="Procedure / Case Entry":
 st.title("บันทึกหัตถการ / Case Entry")
 with st.form("case"):
  st.subheader("1. Patient & procedure")
  a,b,c=st.columns(3);cid=a.text_input("Case ID *",f"PT-DEMO-{len(df)+1:03d}");label=b.text_input("Patient label *",f"Demo Patient {len(df)+1:03d}");proc=c.selectbox("Procedure",["EVAR standard","FEVAR / BEVAR","PMEG","Other"])
  a,b,c=st.columns(3);d=a.date_input("Procedure date",date.today());hospital=b.selectbox("Hospital",["Demo Vascular Center","Participating Hospital A","Participating Hospital B"]);ind=c.selectbox("Indication",["Elective AAA","Ruptured AAA","Symptomatic AAA","Complex AAA","Other"])
  st.subheader("2. Clinical / anatomy");a,b,c=st.columns(3);age=a.number_input("Age",0,120,70);sex=b.selectbox("Sex",["Male","Female","Not recorded"]);diam=c.number_input("AAA maximum diameter (mm)",0,300,60)
  a,b,c=st.columns(3);neck=a.number_input("Neck length (mm)",0,100,15);ang=b.number_input("Neck angulation (degree)",0,180,30);urg=c.selectbox("Urgency",["Elective","Urgent","Ruptured / Emergency"])
  st.subheader("3. Technical outcomes");a,b,c=st.columns(3);success=a.selectbox("Technical success",["Yes","No","Not assessed"]);leak=b.selectbox("Endoleak",["None","Type I","Type II","Type III","Type IV","Unknown"]);reint=c.selectbox("Reintervention",["No","Yes","Unknown"])
  target=st.text_input("Target vessels / fenestration details (Complex / PMEG)");bridge=st.selectbox("Bridging stent",["N/A","Yes","No","Unknown"]);align=st.selectbox("Fenestration alignment",["N/A","Successful","Partial","Unsuccessful","Not recorded"]);notes=st.text_area("Non-identifying notes")
  save=st.form_submit_button("บันทึกข้อมูล (Demo)",type="primary")
 if save:
  if cid in df["Case ID"].values:st.error("Case ID ซ้ำ")
  else:
   new={"Case ID":cid,"Patient label":label,"Procedure":proc,"Date":str(d),"Status":"Review required" if leak!="None" else "Follow-up","Age":age,"Sex":sex,"Indication":ind,"AAA diameter (mm)":diam,"Technical success":success,"Endoleak":leak,"Reintervention":reint,"Last follow-up":"Not yet recorded","Notes":f"{notes}; neck={neck}; angle={ang}; urgency={urg}; target={target}; bridge={bridge}; alignment={align}"}
   st.session_state.records=pd.concat([st.session_state.records,pd.DataFrame([new])],ignore_index=True);st.success("บันทึกลง session แล้ว (ไม่ถาวร)")
elif page=="Follow-up & Outcomes":
 st.title("Follow-up & Outcomes");a,b,c=st.columns(3);a.metric("Follow-up recorded",int((df["Last follow-up"]!="Not yet recorded").sum()));b.metric("Endoleak cases",int((df.Endoleak!="None").sum()));c.metric("Reintervention",int((df.Reintervention=="Yes").sum()))
 st.dataframe(df[["Case ID","Procedure","Last follow-up","Endoleak","Reintervention","Status"]],use_container_width=True,hide_index=True)
 with st.expander("เพิ่ม follow-up demo"):
  cid=st.selectbox("Case ID",df["Case ID"],key="fu");visit=st.date_input("Visit date");outcome=st.selectbox("Outcome",["Stable","Endoleak","Sac enlargement","Reintervention"])
  if st.button("Update follow-up"):
   ix=st.session_state.records.index[st.session_state.records["Case ID"]==cid][0];st.session_state.records.loc[ix,"Last follow-up"]=str(visit)
   if outcome=="Endoleak":st.session_state.records.loc[ix,"Endoleak"]="Type II"
   st.success("Updated in session");st.rerun()
elif page=="Data Analytics":
 st.title("Data Analytics & Research");cohort=st.selectbox("Cohort",["All"]+sorted(df.Procedure.unique()));view=df if cohort=="All" else df[df.Procedure==cohort]
 a,b,c=st.columns(3);a.metric("Cases",len(view));b.metric("Technical success",f"{(view['Technical success']=='Yes').mean()*100:.1f}%");c.metric("Endoleak",int((view.Endoleak!="None").sum()))
 st.plotly_chart(px.histogram(view,x="Procedure",color="Endoleak",barmode="group"),use_container_width=True);st.dataframe(view,use_container_width=True,hide_index=True)
 st.download_button("Export CSV",view.to_csv(index=False).encode("utf-8-sig"),"registry_demo.csv","text/csv")
st.divider();st.caption("Academic prototype only · synthetic data · no persistent database, real auth, audit log, or clinical validation.")
