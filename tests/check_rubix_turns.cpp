// Integration driver: all moves are evaluated by Proteus definitions.
// The Python checker independently verifies every resulting placement.
#define main original_main
#include PROTEUS_TEST_CPP
#undef main
using namespace proteus4;
struct Placement {std::string body;int frame;bool operator==(const Placement& x) const{return body==x.body && frame==x.frame;}};
using State=std::map<std::string,Placement>;
int main(int argc,char** argv) {
 if(argc<3){std::cerr<<"usage: check-rubix-turns WORLD TURN [TURN ...]\n";return 2;}
 initialize("");int failures=0;
 try {
  GraphNormalizer n;n.init();
  auto parse=[](std::string s){return graphParsed("rubix-turn-check",s);};
  auto norm=[&](auto p){if(!p)throw std::runtime_error("missing node");auto h=n.normalize(p);h.waitForCompletion();if(h.status().failed)throw std::runtime_error(h.status().error);};
  std::vector<POVNode> declarationRoots;
  for(const auto& file:{"/public/Informatics/Foundation.pr","/public/Things/rubixCube.pr","/public/Things/rubixTurns.pr"}) {auto root=parse(readFileAsString(std::string(argv[1])+file));declarationRoots.push_back(root);norm(root);}
  std::function<std::string(POVNode,int)> body=[&](POVNode p,int depth) {
   norm(p);if(depth>8)throw std::runtime_error("body depth");
   auto v=p->pItem;std::string text=v->type ? v->type->typeID() : "?";
   if(n.access->physicalList(p)) {
    std::vector<std::string> fields;for(auto child=POVDescription(p).member();child;child=child->next)fields.push_back(body(child,depth+1));
    std::sort(fields.begin(),fields.end());text+="{";for(auto& f:fields)text+=f+";";return text+"}";
   }
   auto facts=n.access->typeFacts(p);
   if(facts.valid && facts.hasValue)text+="="+(facts.overlay==infonState::STR ? v->value->str : v->value->num.val.get_str());
   else text+="=?";
   return text;
  };
  auto snapshot=[&](POVNode p) {
   norm(p);State out;
   for(auto slot=POVDescription(p).member();slot;slot=slot->next) {
    norm(slot);auto name=n.knownField(slot,"slot-name"),occ=n.knownField(slot,"occupant"),frame=n.knownField(slot,"cubie-frame");
    if(!name || !occ || !frame)throw std::runtime_error("missing placement field: "+toString(slot->pItem.get()));
    norm(name);norm(frame);
    if(!(n.access->known(frame)&valueOnly))throw std::runtime_error("unknown frame: "+toString(slot->pItem.get()));
    auto number=frame->pItem->value->num.val;
    if(number.get_den()!=1 || number<1 || number>24)throw std::runtime_error("invalid frame index");
    if(!out.emplace(name->pItem->value->str,Placement{body(occ,0),int(number.get_num().get_si())}).second)
      throw std::runtime_error("duplicate slot description");
   }
   if(out.size()!=26)throw std::runtime_error("placement count "+std::to_string(out.size()));return out;
  };
  std::vector<POVNode> histories;
  std::vector<std::pair<POVNode,State>> snapshots;
  auto emit=[](int step,const State& state) {for(const auto& [slot,v]:state)std::cout<<"STATE "<<step<<" "<<slot<<" "<<v.frame<<" "<<v.body<<std::endl;};
  POVNode previous;
  for(int i=2;i<argc;++i) {
    auto history=parse(std::string(argv[i])+":{T "+(previous ? "?" : "solved-rubix-placements")+" ?}");
    histories.push_back(history);auto first=POVDescription(history).member();
    if(previous)n.addRHS(first,previous);
    else {auto baseline=snapshot(first);snapshots.push_back({first,baseline});emit(0,baseline);}
    auto start=std::chrono::steady_clock::now();
    auto h=n.normalize(history);h.waitForCompletion();
    auto elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cerr<<"TURN "<<argv[i]<<" seconds="<<elapsed<<" steps="<<h.steps().size()<<" failed="<<h.status().failed<<" "<<h.status().error<<std::endl;
    if(h.status().failed)throw std::runtime_error(h.status().error);
    previous=POVDescription(history).member(true);auto result=snapshot(previous);
    snapshots.push_back({previous,result});emit(i-1,result);h.cancel();
  }
  for(const auto& [node,before]:snapshots)if(snapshot(node)!=before)throw std::runtime_error("previous state changed");
  std::cout<<"IMMUTABLE "<<snapshots.size()<<std::endl;
  n.close();
 }catch(const std::exception& e){std::cerr<<"FAIL "<<e.what()<<std::endl;failures++;}
 deinitialize();return failures?1:0;
}
