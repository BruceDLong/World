#include "proteusGraph.hpp"
#include <fstream>
#include <iostream>
#include <stdexcept>
using Node=std::shared_ptr<POV>;
static Node field(Node p,const std::string& name){auto q=p->pItem->fetchField(name);if(!q)throw std::runtime_error("missing "+name);return q;}
static double cubeNumber(Node p){if(getModeBits(p->pItem->value->flags,infonState::evalMode)!=infonState::emLiteral)throw std::runtime_error("unknown number "+p->stringify());return p->pItem->fetchDouble();}
static std::string colorCode(Node color){auto hue=field(color,"hue");if(getModeBits(hue->pItem->value->flags,infonState::evalMode)==infonState::emLiteral)return std::to_string(int(cubeNumber(hue)));if(cubeNumber(field(color,"saturation"))==0){auto brightness=cubeNumber(field(color,"brightness"));if(brightness==1)return "white";if(brightness==.5)return "gray";}throw std::runtime_error("unknown sticker");}
static std::string stickers(Node p){std::string text;for(auto role:{"front-color","top-color","side-color"}){auto color=p->pItem->fetchField(role);if(!color)continue;if(!text.empty())text+=',';text+=colorCode(color);}return text;}

int main(int argc,char**argv){try{
 if(argc!=2)throw std::runtime_error("usage: check-rubix-verbs WORLD");std::cout.setf(std::ios::unitbuf);std::cout.precision(14);
 ProteusCore core;core.init("",false);auto&a=*core.agent;auto&m=a.worldManager;
 auto parse=[&](const std::string&s){auto r=m.parse(s);if(!r.target||!r.error.empty())throw std::runtime_error(r.error);return r.target;};
 std::string declarations="{#rat=*_+_\n";for(auto name:{"Informatics/Foundation.pr","Things/rubixCube.pr","Things/rubixVerbs.pr"}){std::ifstream f(std::string(argv[1])+"/public/"+name);if(!f)throw std::runtime_error(name);declarations+=std::string((std::istreambuf_iterator<char>(f)),{})+"\n";}
 auto defs=parse(declarations+"}");if(!a.normalize(defs)->complete())throw std::runtime_error("declarations");auto original=toString(defs->pItem.get());
 auto mat=[&](Node source){auto destination=std::make_shared<POV>(951);destination->pItem=std::make_shared<infonView>();auto session=a.startSession();auto h=m.materialize(session,source,destination,a.getLocaleBaseName(),a.world,a.identityRegistry,true);if(!h->publications||h->failed())throw std::runtime_error("projection: "+h->detail);destination->worldContext=m.graph.occurrencePath(source);a.endSession(session);return destination;};
 auto project=[&](TCursor& c,const std::string& label,int step){auto parts=mat(field(c.current,"parts"));int count=0;for(auto name:{"center-cubes","edge-cubes","corner-cubes"}){auto group=mat(field(parts,name));for(auto q=group->pItem->value->items.head;q;q=q->next){auto piece=mat(q);auto thing=mat(field(piece,"thing"));auto location=mat(field(thing,"location")),orientation=mat(field(thing,"orientation"));std::string surfaces;auto sides=mat(piece->pItem->value->items.tail);int sideCount=0;for(auto side=sides->pItem->value->items.head;side;side=side->next){auto surface=mat(side);auto color=mat(field(surface,"color"));if(sideCount++)surfaces+=',';surfaces+=colorCode(color);}if(sideCount!=6)throw std::runtime_error("surface count");auto slot=std::to_string(count);std::cout<<"POSE "<<label<<" "<<step<<" "<<slot;for(auto key:{"xloc","yloc","zloc"})std::cout<<" "<<cubeNumber(field(location,key));for(auto key:{"xrot","yrot","zrot"})std::cout<<" "<<cubeNumber(field(orientation,key));std::cout<<" "<<stickers(piece)<<" "<<surfaces<<"\n";++count;}}if(count!=26)throw std::runtime_error("projection count");};
 auto run=[&](std::string label,const std::vector<std::string>& moves,bool projection){std::string text="{T solved-rubix-turn-state:*4+{thing:{location:{zLoc:3.5}}}";for(auto &move:moves)text+=" "+move;text+='}';auto p=parse(text);auto first=p->pItem->value->items.head;first->pParent=p.get();TCursor c(first);c.attach(&m,a.startSession(),a.getLocaleBaseName(),a.world,a.identityRegistry);std::vector<Node> occurrences;std::vector<std::shared_ptr<infonView>> recipes,values;for(auto q=first;q;q=q->next){occurrences.push_back(q);recipes.push_back(q->pItem);}uint64_t maxFrames=0,minFrames=UINT64_MAX;
  for(size_t i=0;i<=moves.size();++i){if(!(i?c.goNext():c.refresh()))throw std::runtime_error(label+" step "+std::to_string(i)+": "+c.status().detail);values.push_back(c.current->pItem);if(c.current!=occurrences[i]||c.session->requests.size()!=1)throw std::runtime_error("cursor storage/history");if(i){maxFrames=std::max(maxFrames,c.request->framesCreated);minFrames=std::min(minFrames,c.request->framesCreated);}
   if(cubeNumber(field(field(field(c.current,"thing"),"location"),"zloc"))!=3.5)throw std::runtime_error("overall pose retention");
   auto positions=field(c.current,"rubix-positions");int count=0;for(auto q=positions->pItem->value->items.head;q;q=q->next){std::cout<<"STATE "<<label<<" "<<i<<" "<<q->pItem->type->normalType()<<" "<<int(cubeNumber(field(q,"cubie-frame")))<<" "<<stickers(field(q,"occupant"))<<"\n";++count;}if(count!=26)throw std::runtime_error("inventory count");if(projection)project(c,label,i);
  }
  if(toString(defs->pItem.get())!=original)throw std::runtime_error("definition mutation");
  for(size_t i=0;i<occurrences.size();++i){auto record=occurrences[i]->cursorValue;if(!record||record->original!=recipes[i])throw std::runtime_error("recipe preservation");}
  for(int i=int(moves.size())-1;i>=0;--i){if(!c.goPrev()||c.current!=occurrences[i]||c.current->pItem!=values[i]||c.request)throw std::runtime_error("backward cache navigation");}
  for(size_t i=1;i<=moves.size();++i){if(!c.goNext()||c.current!=occurrences[i]||c.current->pItem!=values[i]||c.request)throw std::runtime_error("forward cache navigation");}
  if(c.clearCache()!=int(moves.size()))throw std::runtime_error("clear unused model cache");
  if(!c.goPrev()||c.current!=occurrences[moves.size()-1]||toString(c.current->pItem.get())!=toString(values[moves.size()-1].get()))throw std::runtime_error("replay cleared model prefix");
  if(cubeNumber(field(field(field(c.current,"thing"),"location"),"zloc"))!=3.5)throw std::runtime_error("replay pose retention");
  std::cout<<"NAVIGATION "<<label<<" "<<moves.size()<<" backward/forward cache and cleared replay passed\n";
  std::cout<<"WORK "<<label<<" "<<moves.size()<<" "<<minFrames<<" "<<maxFrames<<"\n";a.endSession(c.session);
 };
 for(auto color:{"red","orange","white","yellow","blue","green"}){auto prefix=std::string("turn-")+color+"-face-";run(std::string(color)+"-inverse",{prefix+"clockwise",prefix+"counterclockwise"},false);run(std::string(color)+"-four",std::vector<std::string>(4,prefix+"clockwise"),false);}
 run("example",{"turn-red-face-clockwise","turn-blue-face-counterclockwise"},true);
 for(int n:{8,32,128}){std::vector<std::string> moves;for(int i=0;i<n;++i)moves.push_back(i%2?"turn-blue-face-counterclockwise":"turn-red-face-clockwise");run("mixed"+std::to_string(n),moves,false);}
 core.deInit();std::cout<<"VERBS_OK\n";return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
