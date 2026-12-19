import sys;sys.path.insert(0,'/home/claude/gen')
from km_data import KEY
D='/home/claude/home/transfer-2027/schools/kookmin/';N='①②③④'
V=[('2020 오전',5,"When such young people go to a university they probably discover ++congenial++ souls and enjoy a few years of great happiness.",['kindred','virtuous','romantic','immortal']),
('2020 오전',6,"Once in a dry season, I wrote in large letters across two pages of notebook that innocence ends when one is stripped of the ++delusion++ that one likes oneself.",['belief','confidence','abstraction','misconception']),
('2020 오전',7,"Although it’s ++proverbial++ that you can’t miss what you never had, or what never truly was, romantic notions of black people’s unity and struggle in the past magnify the despair of present realities.",['provable','illuminating','well-known','controversial']),
('2020 오전',8,"Stress leads to symptoms such as elevated heart rate, and altered gastrointestinal and reproductive function. We also know that for both humans and animals, stress can increase ++susceptibility++ to infection.",['defence','immunity','insensitivity','vulnerability']),
('2020 오전',9,"The Foundation for Human Rights ++has decried++ the verdict, saying it is “deeply problematic” and that there is a fundamental flaw in the way in which the International Athletics Federation has approached the issue.",['has pleaded','has criticized','has triggered','has emphasized']),
('2020 오전',10,"Owing to all these differences of outlook a person of given tastes and ++convictions++ may find himself practically an outcast while he lives in one set, although in another set he would be accepted as an entirely ordinary human being.",['boosts','aptitudes','principles','conventions']),
('2020 오후',5,"In 2009, an American toy company opened a huge store on the main shopping street in a major city in China, and the store ++featured++ the company’s famous doll.",['created','liquidated','highlighted','distributed']),
('2020 오후',6,"You may not need a white noise machine, but your dog might. A lot of dogs are very sensitive to noises outside, such as other dogs barking or neighbours coming home late. A white noise machine or fan will ++drown out++ the noises that are keeping your pet up, which will keep your pet from waking you up.",['dualize','amplify','worsen','overwhelm']),
('2020 오후',7,"The Korean War of 1950-1953 destroyed most of the cities and upset the traditional society largely ++intact++ throughout the Japanese colonization.",['inactive','obsolete','struggling','untouched']),
('2020 오후',8,"In the United States, the Friday after Thanksgiving, also known as Black Friday, is the busiest shopping day of the year. There are ++surefire++ methods that business owners use to get customers into their stores on Black Friday.",['bold','supple','popular','foolproof']),
('2020 오후',9,"It’s a landscape like no other on the planet—the colossal glaciers of the Himalaya, which for millennia have been ++replenished++ by monsoons that smother the mountains in new snow each summer.",['recycled','removed','restored','revolved']),
('2020 오후',10,"Courage is the quality of being brave in a dangerous or difficult situation. The word courage comes from the Latin, cor, meaning “heart.” Courageous people have big hearts. They ++go the full distance++ for what they believe in, despite the risks.",['travel the farthest','pursue to the end','keep to themselves','jeopardize their lives']),
('2021 오후1',5,"The more researchers understand about the ingredients found in fruits, vegetables, and herbs, the more impressed they are with the power of those compounds to ++retard++ the bodily breakdown that results in cancer and other chronic diseases.",['level off','speed up','slow down','smooth out']),
('2021 오후1',6,"Many of the poorest countries in the world have had to deal with leaders who had little interest or skill in improving the economic ++lot++ of the citizens of their countries. Far too often they have used their positions to steal millions of dollars for their own use.",['debt','bargain','adversity','condition']),
('2021 오후1',7,"Perhaps the mere fact of coming from a school where each grade had sixteen classes made me look with ++untoward++ disdain on a school where there were barely six classes in a grade.",['unusual','unfaithful','arbitrary','never-ending']),
('2021 오후1',8,"A few light taps upon the pane made him turn to the window. It had begun to snow again. He watched sleepily the flakes, silver and dark, falling ++obliquely++ against the lamplight.",['spirally','squarely','vertically','diagonally']),
('2021 오후1',9,"The origin of the leisure society is the dream of living like a master, with the work done by robots, mechanical slaves. ++The sting in the tail++ of this story of slaves, however, is that once freed, people often become robots themselves, at least in part of their lives.",['The unpleasant pain','The unexpected twist','The inevitable conclusion','The most important lesson'])]
G=[('2020 오전',1,"Loneliness is the ① ++hidden++ scourge of modern life, but a new community initiative ② ++shows++ how social isolation can be ③ ++beaten++, ④ ++lead++ to better health."),
('2020 오전',2,"It is a bad idea to take a shower during a thunderstorm. If lightning ① ++hits++ your house, it can travel through your ② ++plumbing++ and shock anyone ③ ++whoever++ comes into contact with water ④ ++flowing++ through it."),
('2020 오전',3,"Popular opinion among creatives ① ++is++ that art is a process ② ++which++ human beings express some idea or emotion, filter it through personal experience and ③ ++set++ it against a broader cultural context—suggesting then that ④ ++what++ AI generates at the behest of computer scientists is definitely not art, or at all creative."),
('2020 오전',4,"You can find the Disneyland Dad easily at malls, ① ++little league fields++, and ice cream parlors. He usually ② ++accompanies with++ a child busily eating food ③ ++forbidden++ by Mom, wearing new clothes, or ④ ++playing with++ expensive toys."),
('2020 오후',1,"My horse was reluctant ① ++let++ anyone ② ++ride her++ and was content ③ ++to simply roam++ around the paddock. So, ④ ++catching++ her became a problem."),
('2020 오후',2,"Anyone who ① ++loves practice++ without theory is like a sailor ② ++to going out++ to the sea without a rudder or compass and having no ③ ++idea where++ he ④ ++is going++."),
('2020 오후',3,"Thailand is ① ++keenly++ aware of the effects of tourism. Upwards of 34 million people visit the country from ② ++abroad++ every year. With that ③ ++yearly++ influx of people, ④ ++come++ a need to ensure that the natural and cultural wonders Thailand is known for are protected."),
('2020 오후',4,"Minho ① ++told me++ that he had attended a presentation on the gender differences that affect memory. He ② ++mentioned me++ that Dr. Kim gave the presentation. He also ③ ++reminded me++ that Dr. Kim wrote several articles on memory and ④ ++informed me++ of the next presentation."),
('2021 오후1',1,"I ① ++would have++ every student ② ++come to knowing++, and the sooner the better, ③ ++that++ there can be no thorough appreciation of the literature or culture of any country ④ ++ancient or modern++ without an exact knowledge of the language."),
('2021 오후1',2,"That all men are equal is an assertion ① ++which++, at ordinary times, no sane human being has ever given his assent. A man who ② ++has to undergo++ a dangerous operation does not ③ ++act on++ the supposition that one doctor is ④ ++just as good as++ another."),
('2021 오후1',3,"More recently, when Slavs found themselves ① ++ruled by tyrants++ and saw no hope of escaping, some gloomily concluded that there ② ++must be something++ in the character of Slavs which ③ ++dooms them being enslaved++. This is ④ ++false reasoning++ and no free person can believe that."),
('2021 오후1',4,"① ++Humanity++ can only have ② ++a satisfied sense++ of direction when it can calculate ③ ++its achievements++ with the help of an economics which understands that success even in the material world is not obtained ④ ++by the exclusive pursuit++ of self-interest.")]
MK='## 문제 원문 (밑줄 표시)'
def put(f,before,blk):
    s=open(D+f,encoding='utf-8').read()
    if MK in s: s=s[:s.index(MK)]+s[s.index(before):]
    assert before in s;s=s.replace(before,blk+before,1);open(D+f,'w',encoding='utf-8').write(s)
b=MK+'\n- 시험지의 밑줄을 그대로 표시했습니다. 정답은 학교 정답표입니다\n\n'
for e,n,q,o in V:
    a=KEY[e][n-1];b+='### %s %d번\n%s\n\n- %s\n- **정답** %s %s\n\n'%(e,n,q,' '.join('%s %s'%(N[i],x) for i,x in enumerate(o)),N[a-1],o[a-1])
put('vocab.md','## 5~10번 구간 17문제',b)
b=MK+'\n- 시험지의 밑줄 네 곳을 그대로 표시했습니다. 틀린 곳과 고친 모양은 아래 "12문제 전체" 표에 있습니다\n\n'
for e,n,q in G: b+='### %s %d번\n%s\n\n- **정답** %s\n\n'%(e,n,q,N[KEY[e][n-1]-1])
put('grammar.md','## 12문제 전체',b)
