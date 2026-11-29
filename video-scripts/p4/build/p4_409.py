from p4h import *
PETS=(['Cat','Dog','Fish','Rabbit'],[5,8,3,2])
def L1():
    sl=[]
    sl.append(welcome('Recording and displaying data','Data','how to collect data, show it in a bar chart and answer questions about it'))
    sl.append(std('learn','Let’s remember: tally marks',ST(('||||  = 5',G),('Four lines, then a line across',INK)),[],["Let's remember something first. We can count with tally marks. Four lines, and then a line across makes 5."]))
    sl.append(std('learn','Let’s remember: counting in ones',ST('3 children like cats','5 children like dogs'),[],["We count how many of each. 3 children like cats and 5 children like dogs."]))
    Q='Which pet is the most popular?'
    sl.append(std('learn',Q,v_table(['Pet','Votes'],[('Cat','5'),('Dog','8'),('Fish','3'),('Rabbit','2')],cw=420),[('Data is information we collect',INK)],["Let's look at some data. We asked children to choose a favourite pet. Data is information that we collect. Here are the results in a table."]))
    sl.append(std('learn',Q,v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes'),[('A bar chart shows the data as bars',INK)],["We can show the data in a bar chart. Each bar shows how many votes a pet got. A taller bar means more votes."]))
    sl.append(std('learn',Q,v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes',hl=1,hl_at=0.0),[('The tallest bar is Dog',G)],["The tallest bar is for the dog. So the dog is the most popular pet."]))
    sl.append(std('learn','How many more dogs than cats?',v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes'),[('Dog 8, Cat 5',INK),('8 − 5 = 3 more',G)],["Now let's compare. How many more children chose dogs than cats? Dogs got 8 votes and cats got 5. 8 minus 5 is 3. So 3 more."]))
    sl.append(std('ex','Which pet got the fewest votes?',v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes',hl=3,hl_at=0.0),[('The shortest bar is Rabbit',INK),('Rabbit got the fewest votes',G)],["Let's try another one. Which pet got the fewest votes? The shortest bar is the rabbit, with 2 votes."]))
    sl.append(std('ex','How many children voted altogether?',v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes'),[('5 + 8 + 3 + 2',INK),('18 children',G)],["How many children voted altogether? We add all the bars. 5 plus 8 is 13, plus 3 is 16, plus 2 is 18. 18 children voted."]))
    sl.append(std('turn','How many children chose fish?',v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes',hl=2,hl_at='ta'),[('Answer: 3',G)],["Now it's your turn. How many children chose fish? Think about it.","The answer is 3. The bar for fish reaches 3."],think=True))
    sl.append(std('turn','How many more chose dogs than rabbits?',v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes'),[('Answer: 6 more',G)],["Here is another one. How many more children chose dogs than rabbits? Think about it.","The answer is 6. Dogs got 8 and rabbits got 2. 8 minus 2 is 6."],think=True))
    sl.append(real2('Favourite fruit','5 children chose apples and 7 chose bananas. How many chose fruit altogether?','5 + 7 = ?','12','Add the two bars'))
    sl.append(real2('Weather','In one week there were 4 sunny days and 2 rainy days. How many more sunny days?','4 − 2 = ?','2 more','Take the shorter bar from the taller bar'))
    sl.append(real2('Sports','6 children like football and 4 like tennis. How many more like football?','6 − 4 = ?','2 more','Compare the two bars'))
    sl.append(real2('Colours','3 children like red, 4 like blue and 5 like green. How many children are there?','3 + 4 + 5 = ?','12','Add all the bars'))
    sl.append(mis2('Mistake 1: reading the wrong bar',v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes',hl=1,hl_at=0.0),'Many students may read the dog bar when asked about cats','Find the right label first','Cat: 5',"Let's look at some common mistakes. Many students may read the dog bar when asked about cats. But we must find the right label first. Cat got 5 votes."))
    sl.append(mis2('Mistake 2: reading between the lines',v_barchart(*PETS,ymax=8,ystep=1,unit_lab='Votes'),'Many students may read the top of a bar wrongly and say 4 instead of 5','Follow the top of the bar across to the scale','Cat: 5',"Many students may read the top of a bar wrongly. We should follow the top of the bar across to the scale. The cat bar reaches 5."))
    sl.append(mis2('Mistake 3: adding instead of comparing',ST('Dog 8, Cat 5'),'Many students may add 8 and 5 when asked how many more','How many more means find the difference','8 − 5 = 3',"Many students may add 8 and 5 when asked how many more. But how many more means find the difference. 8 minus 5 is 3."))
    sl.append(mk_recap('Recording and displaying data',['Data is information we collect','Tally marks help us count','A bar chart shows data as bars','The tallest bar has the most'],"Data is information we collect. Tally marks help us count. A bar chart shows data as bars. The tallest bar has the most."))
    return sl
def L2():
    sl=[]
    TB=[('Sam','4','3'),('Mia','6','2'),('Ali','5','5')]
    def tb(**k): return v_table(['Name','Goals','Assists'],TB,cw=420,**k)
    sl.append(welcome('Reading tables','Data','how to read information from a table'))
    sl.append(std('learn','Let’s remember: rows and columns',ST('Rows go across','Columns go down'),[],["Let's remember something first. In a table, rows go across, and columns go down."]))
    sl.append(std('learn','Let’s remember: adding',ST(('4 + 3 = 7',G)),[],["We will also add numbers from the table. 4 plus 3 is 7."]))
    Q='How many goals did Mia score?'
    sl.append(std('learn',Q,tb(),[('A table organises information',INK)],["Let's read a table. It shows the goals and assists for three players."]))
    sl.append(std('learn',Q,tb(hl=(1,1),hl_at=1.0),[('Find Mia in the rows, then Goals in the columns',INK),('Mia scored 6 goals',G)],["Find Mia in the rows. Then find Goals in the columns. Where they meet is the answer. Mia scored 6 goals."]))
    sl.append(std('learn','Who scored the most goals?',tb(hl=(1,1),hl_at=0.0),[('Compare the Goals column: 4, 6, 5',INK),('Mia scored the most',G)],["Who scored the most goals? We compare the numbers in the Goals column. 4, 6 and 5. The biggest is 6, so Mia scored the most."]))
    sl.append(std('learn','How many goals and assists did Sam have?',tb(hl=(0,1),hl_at=0.0),[('4 + 3 = 7',G)],["How many goals and assists did Sam have altogether? Sam has 4 goals and 3 assists. 4 plus 3 is 7."]))
    sl.append(std('ex','How many assists did Ali have?',tb(hl=(2,2),hl_at=1.0),[('Ali row, Assists column: 5',G)],["Let's try another one. How many assists did Ali have? Find the Ali row and the Assists column. It is 5."]))
    sl.append(std('ex','How many goals did Sam and Mia score together?',ST('Sam 4','Mia 6','4 + 6 = 10',('10 goals',G)),[],["How many goals did Sam and Mia score together? Sam scored 4 and Mia scored 6. 4 plus 6 is 10."]))
    sl.append(std('turn','Who had the most assists?',tb(hl=(2,2),hl_at='ta'),[('Answer: Ali',G)],["Now it's your turn. Who had the most assists? Think about it.","The answer is Ali, with 5 assists."],think=True))
    sl.append(std('turn','How many goals did all three players score?',ST('4 + 6 + 5 = 15',y0=330),[('Answer: 15',G)],["Here is another one. How many goals did all three players score altogether? Think about it.","The answer is 15. 4 plus 6 plus 5 is 15."],think=True))
    sl.append(real2('Bus timetable','A bus leaves at 8:15 and arrives at 8:45. How long is the journey?','8:15 → 8:45','30 minutes','Count on from 8:15 to 8:45'))
    sl.append(real2('Class scores','Jo scored 8 and Tom scored 6 in a quiz. How many more did Jo score?','8 − 6 = ?','2 more','Subtract to compare'))
    sl.append(real2('Lunch menu','Pizza costs £2 and juice costs £1. What is the cost of both?','£2 + £1 = ?','£3','Add the two prices'))
    sl.append(real2('Pet table','The table shows 7 cats and 4 dogs. How many pets are there?','7 + 4 = ?','11','Add the two numbers'))
    sl.append(mis2('Mistake 1: reading the wrong row',tb(hl=(0,1),hl_at=0.0),'Many students may read Sam’s row and say 4 for Mia','Find Mia’s row first','Mia: 6',"Let's look at some common mistakes. Many students may read Sam's row and say 4 for Mia. But we must find Mia's row first. Mia scored 6."))
    sl.append(mis2('Mistake 2: reading the wrong column',tb(hl=(1,2),hl_at=0.0),'Many students may read the Assists column and say 2','Check the question: goals','Mia: 6 goals',"Many students may read the Assists column and say 2. But the question asks about goals. Mia scored 6 goals."))
    sl.append(mis2('Mistake 3: not adding all the numbers',ST('4 + 6 + 5'),'Many students may add only two numbers and write 10','Add every number in the column','4 + 6 + 5 = 15',"Many students may add only two numbers and write 10. But we must add every number in the column. 4 plus 6 plus 5 is 15."))
    sl.append(mk_recap('Reading tables',['Rows go across and columns go down','Find the right row and the right column','Compare numbers to find the most or least','Add the numbers to find a total'],"Rows go across and columns go down. Find the right row and the right column. Compare numbers to find the most or the least. Add the numbers to find a total."))
    return sl
def L3():
    sl=[]
    CA=[[['4','8'],['3','7']],[['12','20'],['11','15']]]
    sl.append(welcome('Venn and Carroll diagrams','Data','how to sort things into groups using Venn and Carroll diagrams'))
    sl.append(std('learn','Let’s remember: sorting',ST('Sort things by a rule','Even numbers and odd numbers'),[],["Let's remember something first. To sort, we use a rule. For example, we can sort numbers into even and odd."]))
    sl.append(std('learn','Let’s remember: groups',ST('Some things belong to both groups','Some belong to just one'),[],["Sometimes something belongs to two groups. Sometimes it belongs to just one."]))
    Q='Who likes both pizza and pasta?'
    sl.append(std('learn',Q,v_venn('Pizza','Pasta',['Ali','Zoe'],['Mia','Jo'],['Sam']),[('A Venn diagram sorts into overlapping circles',INK)],["Let's use a Venn diagram. It has two circles that overlap. The left circle is for children who like pizza. The right circle is for children who like pasta."]))
    sl.append(std('learn',Q,v_venn('Pizza','Pasta',['Ali','Zoe'],['Mia','Jo'],['Sam'],at=0.0),[('The middle is for both: Mia and Jo',G)],["The middle, where the circles overlap, is for children who like both. Mia and Jo like both pizza and pasta."]))
    sl.append(std('learn','Where does 12 go?',v_carroll('Even','Odd','Under 10','10 or more',CA),[('A Carroll diagram sorts using a table',INK)],["Now a Carroll diagram. It is a table that sorts with two rules. Here we sort by even or odd, and by under 10 or 10 or more."]))
    sl.append(std('learn','Where does 12 go?',v_carroll('Even','Odd','Under 10','10 or more',CA,at=0.0),[('12 is even and 10 or more',G)],["Where does 12 go? 12 is even, and it is 10 or more. So 12 goes in the box for even and 10 or more."]))
    sl.append(std('ex','Who likes only pasta?',v_venn('Pizza','Pasta',['Ali','Zoe'],['Mia','Jo'],['Sam'],at=0.0),[('Only the right circle: Sam',G)],["Let's try another one. Who likes only pasta? We look at the right circle, outside the middle. That is Sam."]))
    sl.append(std('ex','Where does 7 go?',v_carroll('Even','Odd','Under 10','10 or more',CA,at=0.0),[('7 is odd and under 10',G)],["Where does 7 go? 7 is odd, and it is under 10. So it goes in the box for odd and under 10."]))
    sl.append(std('turn','Who likes only pizza?',v_venn('Pizza','Pasta',['Ali','Zoe'],['Mia','Jo'],['Sam'],at=0.0),[('Answer: Ali and Zoe',G)],["Now it's your turn. Who likes only pizza? Think about it.","The answer is Ali and Zoe. They are in the left circle only."],think=True))
    sl.append(std('turn','Where does 15 go?',v_carroll('Even','Odd','Under 10','10 or more',CA,at=0.0),[('Answer: odd and 10 or more',G)],["Here is another one. Where does 15 go? Think about it.","The answer is odd, and 10 or more. 15 is odd and it is more than 10."],think=True))
    sl.append(real2('Clubs','Ben is in both chess club and art club. Which part of a Venn diagram is he in?','Both clubs','The middle','The overlap is for both'))
    sl.append(real2('Sorting numbers','Where does 9 go in a Carroll diagram of even or odd and under 10 or 10 or more?','9','Odd, under 10','9 is odd, and under 10'))
    sl.append(real2('Pets','Mia has a cat and a dog. Which part of a Venn diagram of cat owners and dog owners is she in?','Cat and dog','The middle','She belongs to both'))
    sl.append(real2('Sports','Zara only plays tennis. Which part of a Venn diagram of football and tennis is she in?','Only tennis','Tennis circle only','She belongs to one group'))
    sl.append(mis2('Mistake 1: choosing only one circle',v_venn('Pizza','Pasta',['Ali','Zoe'],['Mia','Jo'],['Sam'],at=0.0),'Many students may put Mia in only the pizza circle','Mia likes both, so she goes in the middle','Mia: middle',"Let's look at some common mistakes. Many students may put Mia in only the pizza circle. But Mia likes both, so she goes in the middle."))
    sl.append(mis2('Mistake 2: sorting by one rule only',v_carroll('Even','Odd','Under 10','10 or more',CA,at=0.0),'Many students may only check even or odd','Check both rules: even or odd, and under 10 or 10 or more','12: even and 10 or more',"Many students may only check even or odd. But we must check both rules. 12 is even and 10 or more."))
    sl.append(mis2('Mistake 3: forgetting something',v_venn('Pizza','Pasta',['Ali','Zoe'],['Mia','Jo'],['Sam'],at=0.0),'Many students may forget someone who likes neither','Items outside both circles go outside','Outside the circles',"Many students may forget someone who likes neither. But those items go outside both circles."))
    sl.append(mk_recap('Venn and Carroll diagrams',['Sort using a rule','In a Venn diagram, the middle is for both','A Carroll diagram sorts using two rules','Check every item belongs somewhere'],"Sort using a rule. In a Venn diagram, the middle is for both groups. A Carroll diagram sorts using two rules. Check that every item belongs somewhere."))
    return sl
def L4():
    sl=[]
    sl.append(welcome('How likely is it?','Data','how to describe chance with impossible, unlikely, even chance, likely and certain'))
    sl.append(std('learn','Let’s remember: sure or not sure',ST('Some things will happen','Some things will not happen'),[],["Let's remember something first. Some things will definitely happen. Some things will definitely not happen."]))
    sl.append(std('learn','Let’s remember: coin and dice',ST('A coin has 2 sides','A dice has 6 sides'),[],["A coin has 2 sides, heads and tails. A dice has 6 sides."]))
    Q='How likely is it?'
    sl.append(std('learn',Q,v_chance(),[('We describe chance with words',INK)],["We use words to say how likely something is. From impossible, to unlikely, to even chance, to likely, to certain."]))
    sl.append(std('learn','The sun will rise tomorrow',v_chance(marks=[(4,'Sun rises',2.5)],at=0.0),[('Certain: it will definitely happen',G)],["The sun will rise tomorrow. This will definitely happen, so it is certain."]))
    sl.append(std('learn','A dog will fly',v_chance(marks=[(0,'A dog flies',2.5)],at=0.0),[('Impossible: it cannot happen',G)],["A dog will fly. This cannot happen, so it is impossible."]))
    sl.append(std('learn','A coin lands on heads',v_chance(marks=[(2,'Heads',2.5)],at=0.0),[('Even chance: heads and tails are equally likely',G)],["A coin lands on heads. There are 2 sides, so heads and tails are equally likely. We call this even chance."]))
    sl.append(std('ex','Rolling a 6 on a dice',v_chance(marks=[(1,'Rolling a 6',2.5)],at=0.0),[('1 side out of 6: unlikely',G)],["Let's try another one. Rolling a 6 on a dice. There is only 1 side out of 6, so it is unlikely."]))
    sl.append(std('ex','Rolling a number less than 6',v_chance(marks=[(3,'Less than 6',2.5)],at=0.0),[('5 sides out of 6: likely',G)],["Rolling a number less than 6. There are 5 sides out of 6, so it is likely."]))
    sl.append(std('turn','A bag has only red counters. Pick a red one.',v_chance(marks=[(4,'Red','ta')],at=0.0),[('Answer: Certain',G)],["Now it's your turn. A bag has only red counters. How likely is it that you pick a red one? Think about it.","The answer is certain. Every counter is red."],think=True))
    sl.append(std('turn','A bag has only red counters. Pick a blue one.',v_chance(marks=[(0,'Blue','ta')],at=0.0),[('Answer: Impossible',G)],["Here is another one. How likely is it that you pick a blue counter from a bag of red counters? Think about it.","The answer is impossible. There are no blue counters."],think=True))
    sl.append(real2('Weather','It is the middle of winter in Scotland. How likely is snow?','Snow in winter','Likely','It often snows, but not every day'))
    sl.append(real2('Dice','You roll a dice. How likely is a number from 1 to 6?','1 to 6','Certain','Every side is from 1 to 6'))
    sl.append(real2('Coins','You flip a coin. How likely is tails?','Tails','Even chance','There are 2 equal sides'))
    sl.append(real2('School','A school pupil is 3 metres tall. How likely is that?','3 m tall','Impossible','No pupil is that tall'))
    sl.append(mis2('Mistake 1: thinking even chance means certain',v_chance(marks=[(2,'Heads',0.0)],at=0.0),'Many students may say heads is certain','There are 2 equal sides, so it is even chance','Even chance',"Let's look at some common mistakes. Many students may say heads is certain. But there are 2 equal sides, so it is even chance."))
    sl.append(mis2('Mistake 2: mixing up unlikely and impossible',v_chance(marks=[(1,'Rolling a 6',0.0)],at=0.0),'Many students may say rolling a 6 is impossible','It can happen, so it is unlikely','Unlikely',"Many students may say rolling a 6 is impossible. But it can happen, so it is unlikely."))
    sl.append(mis2('Mistake 3: thinking a chance is guaranteed',v_chance(marks=[(3,'Less than 6',0.0)],at=0.0),'Many students may say likely means it will always happen','Likely means probably, not always','Likely, not certain',"Many students may say likely means it will always happen. But likely means probably, not always. Certain is the one that always happens."))
    sl.append(mk_recap('How likely is it?',['Impossible means it cannot happen','Unlikely means it probably will not happen','Even chance means equally likely','Likely and certain mean it probably or definitely will happen'],"Impossible means it cannot happen. Unlikely means it probably will not. Even chance means equally likely. Likely and certain mean it probably or definitely will happen."))
    return sl
