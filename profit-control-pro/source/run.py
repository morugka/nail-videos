import subprocess,sys,os,shutil,openpyxl
PROFILE='/tmp/pcp_lo_profile_%d'%os.getpid()   # one LibreOffice profile per process
XCU='''<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item></oor:items>'''
def profile():
    global PROFILE; PROFILE='/tmp/pcp_lo_profile_%d'%os.getpid()
    os.makedirs(PROFILE+'/user',exist_ok=True); f=PROFILE+'/user/registrymodifications.xcu'
    if not os.path.exists(f): open(f,'w').write(XCU)
def calc(src,outdir):
    profile(); os.makedirs(outdir,exist_ok=True)
    subprocess.run(['soffice','-env:UserInstallation=file://'+PROFILE,'--headless','--convert-to','xlsx:Calc MS Excel 2007 XML','--outdir',outdir,src],check=True,capture_output=True,timeout=300)
    return openpyxl.load_workbook(os.path.join(outdir,os.path.basename(src)),data_only=True)
def getter(book,wb):
    def g(n,dr=0,dc=0):
        s,r,c=book.pos[n]; return wb[s].cell(r+1+dr,c+1+dc).value
    return g
def errors(wb):
    return [(w.title,c.coordinate,c.value) for w in wb for row in w.iter_rows() for c in row if isinstance(c.value,str) and c.value.startswith('#') and c.value[1:2].isupper()]
