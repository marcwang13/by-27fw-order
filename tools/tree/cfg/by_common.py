import json, subprocess
def story(repo):
    o=subprocess.run(['node','-e',f"global.window={{}};require('{repo}/story.js');console.log(JSON.stringify(window.BY_STORY.series||{{}}))"],capture_output=True,text=True).stdout
    return json.loads(o)
def mk_intro(ST):
    def intro(name,v):
        for k in (name,'配件|'+name):
            if k in ST:
                s=ST[k]; return s['gist']+''.join(s.get('lines',[])[:1])
        return ''
    return intro
