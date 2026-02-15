---
title: "wikitext学习笔记"
created: 2017-09-23T05:50:21
modified: 2017-09-23T13:32:21
---

<$reveal type="nomatch" state="$:/state/SampleReveal2" text="show">

<$button set="$:/state/SampleReveal2" setTo="show" class="tc-btn-invisible">{{$:/core/images/chevron-down}} 显示</$button>

</$reveal>
<$reveal type="match" state="$:/state/SampleReveal2" text="show">

<$button set="$:/state/SampleReveal2" setTo="hide" class="tc-btn-invisible">{{$:/core/images/chevron-up}} 隐藏</$button>

<div style="border-style:solid; border-width:1px; border-color:#aaa">

# This is the revealed content

</div>

</$reveal>

---
<$button popup="$:/SamplePopupState" class="tc-btn-invisible">{{$:/core/images/chevron-down}} 显示</$button>

<$reveal type="popup" state="$:/SamplePopupState">
<div class="tc-drop-down">

# This is the popup

</div>
</$reveal>


<$navigator story="$:/_MySubStoryList" history="$:/_MySubHistoryList">

Click this link to get started: [[ORBIS]]

<$list filter="[list[$:/_MySubStoryList]]" history="$:/_MySubHistoryList">
<hr/>
<div>

# <$button message="tm-close-tiddler" class="tc-btn-invisible">{{$:/core/images/close-button}}</$button> <$view field="title"/>
其他内容
<$transclude mode="block"/>

</div>
<hr/>
</$list>

</$navigator>

---

### **硬换行：**
"""

This is a line
and this is a new line
while this is yet another line
and this is the final one
apart from this one
"""




This is the content of ORBIS: 

<<<

{{ORBIS}}

<<<

TiddlerA was modified on {{wikitext学习笔记!!modified}}

### **宏变量：**


<$set name=animal value=zebra>
<<animal>>
</$set>


<$password>

