#target illustrator
(function(){
var ROOT="@ROOT@", OUT="@OUT@", NAME="@NAME@";
app.userInteractionLevel=UserInteractionLevel.DONTDISPLAYALERTS;
var log=[];function L_(m){var f=new File(ROOT+"/dbg.txt");f.open("a");f.writeln(m);f.close();}
function readF(p){var f=new File(p);f.encoding="UTF-8";f.open("r");var s=f.read();f.close();return s;}
var d=app.open(new File(ROOT+"/svg/master.svg"));
var ab0=d.artboards[0].artboardRect, X0=ab0[0], Y0=ab0[1];
log.push("ab "+ab0);
var B=[["Active","01 Active",0,466,466],["AOD","02 AOD",566,466,466],["Complications","03 Complications",1132,466,466],["Active_390x450","04 Active 390x450",1698,390,450]];
function find(c,n){for(var i=0;i<c.groupItems.length;i++){if(c.groupItems[i].name==n)return c.groupItems[i];}return null;}
function hex(h){var c=new RGBColor();c.red=parseInt(h.substr(1,2),16);c.green=parseInt(h.substr(3,2),16);c.blue=parseInt(h.substr(5,2),16);return c;}
var texts=eval("("+readF(ROOT+"/svg/texts.json")+")");
// artboards
for(var b=0;b<B.length;b++){var r=[X0+B[b][2],Y0,X0+B[b][2]+B[b][3],Y0-B[b][4]];
  if(b==0){d.artboards[0].artboardRect=r;d.artboards[0].name=B[b][1];}else{var a=d.artboards.add(r);a.name=B[b][1];}}
// locate board groups wherever the importer put them (layer or group)
function locate(n){var i,l;for(i=0;i<d.layers.length;i++){l=d.layers[i];if(l.name==n)return l;var g=find(l,n);if(g)return g;}return null;}
for(b=B.length-1;b>=0;b--){
  L_("board "+B[b][0]);  var src=locate(("Board_"+B[b][0]).replace(/_/g," "));if(!src){log.push("missing "+B[b][0]);continue;}
  var L;
  if(src.typename=="Layer"){L=src;L.name=B[b][1];}
  else{L=d.layers.add();L.name=B[b][1];var inn=src.groupItems[0];if(inn.groupItems.length==1&&inn.groupItems[0].groupItems.length>3)inn=inn.groupItems[0];
    L_("kids "+inn.pageItems.length);var kids=[];for(var k=0;k<inn.pageItems.length;k++)kids.push(inn.pageItems[k]);
    for(k=kids.length-1;k>=0;k--){var it=kids[k],nm=it.name;if(!nm&&it.typename=="GroupItem"){for(var z=0;z<it.groupItems.length;z++)if(it.groupItems[z].name){nm=it.groupItems[z].name;break;}}
      var SL=L.layers.add();SL.name=nm||"Art";it.move(SL,ElementPlacement.PLACEATBEGINNING);}
L_("rm");    src.remove();}
  // live text, grouped by item
  var TL=L.layers.add();TL.name="Live Text";
  for(var t=0;t<texts.length;t++){var q=texts[t];if(q.board!=B[b][0])continue;
    L_("t "+q.name);    var tf=TL.textFrames.add();tf.contents=q.text;tf.name=q.name;
    var ca=tf.textRange.characterAttributes;ca.textFont=app.textFonts.getByName(q.font);ca.size=q.size;ca.tracking=q.track/q.size*1000;if(q.fill=="none")ca.fillColor=new NoColor();else ca.fillColor=hex(q.fill);if(q.stroke){ca.strokeColor=hex(q.stroke);ca.strokeWeight=q.sw;tf.textRange.characterAttributes.strokeWeight=q.sw;}
    ca.kerningMethod=AutoKernType.NOAUTOKERN;
    if(q.lining)ca.figureStyle=FigureStyleType.PROPORTIONAL;
    tf.position=[X0+q.ox+q.x,Y0];tf.position=[X0+q.ox+q.x,Y0];
    tf.translate(X0+q.ox+q.x-tf.anchor[0],Y0-q.oy-q.y-tf.anchor[1]);
    if(q.hidden){tf.note="Editable copy of the rose gold text (outlined so it can carry the gradient). Show to edit.";tf.hidden=true;}
  }
  for(var hh=0;hh<L.layers.length;hh++){if(/^Hands/.test(L.layers[hh].name)){TL.move(L.layers[hh],ElementPlacement.PLACEAFTER);break;}}
}
for(var i=d.layers.length-1;i>=0;i--){var l=d.layers[i];if(l.pageItems.length==0&&l.layers.length==0){l.remove();continue;}for(k=0;k<l.layers.length;k++)log.push("   "+l.layers[k].name+" "+l.layers[k].pageItems.length);log.push("layer "+l.name+" items "+l.pageItems.length+" sub "+l.layers.length);}
L_("poster");var PL=d.layers.add();PL.name="05 Poster";var pi=PL.placedItems.add();pi.file=new File(OUT+"/Links/Guilloche_Live_Poster.png");pi.name="Guilloche_Live_Poster";pi.width=480;pi.height=600;pi.position=[X0,Y0-566];
PL.zOrder(ZOrderMethod.SENDTOBACK);var pa=d.artboards.add([X0,Y0-566,X0+480,Y0-1166]);pa.name="05 Poster";d.artboards.setActiveArtboardIndex(0);
L_("save");var opt=new IllustratorSaveOptions();opt.compatibility=Compatibility.ILLUSTRATOR24;opt.pdfCompatible=true;opt.embedICCProfile=true;
d.saveAs(new File(OUT+"/"+NAME+".ai"),opt);
L_("export");for(b=0;b<B.length;b++){d.artboards.setActiveArtboardIndex(b);var e=new ExportOptionsPNG24();e.artBoardClipping=true;e.transparency=true;e.antiAliasing=true;e.horizontalScale=e.verticalScale=300;
  d.exportFile(new File(OUT+"/"+B[b][1].replace(/ /g,"_")+".png"),ExportType.PNG24,e);}
return log.join("\n");
})();
