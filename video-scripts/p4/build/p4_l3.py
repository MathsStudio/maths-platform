from p4eng import *
G=GREEN
sl=[]
def NL(lo,hi_,st,marks=(),jumps=(),le=1,**k): return v_nline(lo,hi_,st,marks=marks,jumps=jumps,label_every=le,**k)
sl.append(title('Rounding','To the nearest 10 and 100',"Welcome to MathsStudio. Today we are learning how to round numbers to the nearest 10 and the nearest 100."))
sl.append(std('learn','Let’s remember: between two tens',NL(30,40,1,[(34,'34',2.0,None)],le=2),[('34 is between 30 and 40',G)],
  ["Let's remember something first. Look at the number line. 34 sits between 30 and 40."]))
sl.append(std('learn','Which ten is it closer to?',NL(30,40,1,[(34,'34',0.3,None)],[(30,34,1.5,'4 away'),(34,40,3.5,'6 away')],le=2),[('34 is closer to 30',G)],
  ["34 is 4 steps from 30, and 6 steps from 40. So 34 is closer to 30. Rounding means moving a number to the closer ten or hundred."]))
Q='Round 583 to the nearest 10'
sl.append(std('learn',Q,NL(580,590,1,[(583,'583',2.5,None)],le=5),[('583 is between 580 and 590',INK)],
  ["Let's round 583 to the nearest 10. First, find the two tens it sits between. 583 is between 580 and 590."]))
sl.append(std('learn',Q,NL(580,590,1,[(583,'583',0.2,None)],[(580,583,1.5,'3 away'),(583,590,3.5,'7 away')],le=5),[('583 is closer to 580',G)],
  ["Now see which one is closer. 583 is 3 steps from 580, and 7 steps from 590. So 583 is closer to 580."]))
sl.append(std('learn',Q,NL(580,590,1,[(583,'583',0.2,None),(580,'580',4.5,GREEN)],le=5),[('Look at the ones digit: 3',INK),('Less than 5, so round down',INK),('583 → 580',G)],
  ["There is a quick way. Look at the ones digit. It is 3. If the digit is less than 5, round down. If it is 5 or more, round up. 3 is less than 5, so 583 rounds down to 580."]))
sl.append(std('learn','Round 583 to the nearest 100',NL(500,600,10,[(583,'583',0.2,None),(600,'600',5.0,GREEN)],le=5),[('Look at the tens digit: 8',INK),('5 or more, so round up',INK),('583 → 600',G)],
  ["Now let's round 583 to the nearest 100. This time we look at the tens digit. It is 8. 8 is 5 or more, so we round up. 583 rounds up to 600."]))
sl.append(std('ex','Round 276 to the nearest 10',NL(270,280,1,[(276,'276',1.0,None),(280,'280',5.0,GREEN)],le=5),[('The ones digit is 6, so round up',INK),('276 → 280',G)],
  ["Let's try another one. Round 276 to the nearest 10. Look at the ones digit. It is 6, which is 5 or more, so round up. 276 rounds to 280."]))
sl.append(std('ex','Round 429 to the nearest 100',NL(400,500,10,[(429,'429',1.0,None),(400,'400',5.0,GREEN)],le=5),[('The tens digit is 2, so round down',INK),('429 → 400',G)],
  ["Round 429 to the nearest 100. Look at the tens digit. It is 2, which is less than 5, so round down. 429 rounds to 400."]))
sl.append(std('turn','Round 645 to the nearest 10',NL(640,650,1,[(645,'645',0.5,None),(650,'650','ta',GREEN)],le=5),[('Answer: 650',G),('The ones digit is 5, so round up',INK),('645 → 650',G)],
  ["Now it's your turn. Round 645 to the nearest 10. Think about it.","The answer is 650. Did you get the same? The ones digit is 5, and 5 rounds up. So 645 rounds up to 650."],think=True))
sl.append(std('turn','Round 817 to the nearest 100',NL(800,900,10,[(817,'817',0.5,None),(800,'800','ta',GREEN)],le=5),[('Answer: 800',G),('The tens digit is 1, so round down',INK),('817 → 800',G)],
  ["Here is another one. Round 817 to the nearest 100. Think about it.","The answer is 800. The tens digit is 1, which is less than 5, so we round down. 817 rounds to 800."],think=True))
sl.append(real('Football crowd','A football match had a crowd of 372. Round this to the nearest 100.','372 → ?','400','The tens digit is 7, so round up',
  ["Rounding is useful in real life. A football match had a crowd of 372. Round this to the nearest 100. Think about it.","The answer is 400. The tens digit is 7, which is 5 or more, so we round up to 400."]))
sl.append(real('School pupils','A school has 463 pupils. Round this to the nearest 10.','463 → ?','460','The ones digit is 3, so round down',
  ["A school has 463 pupils. Round this to the nearest 10. Think about it.","The answer is 460. The ones digit is 3, which is less than 5, so we round down to 460."]))
sl.append(real('A long journey','A car journey is 285 miles. Round this to the nearest 100.','285 → ?','300 miles','The tens digit is 8, so round up',
  ["A car journey is 285 miles. Round this to the nearest 100. Think about it.","The answer is 300 miles. The tens digit is 8, so we round up to 300."]))
sl.append(real('A stadium','A stadium holds 650 people. Round this to the nearest 100.','650 → ?','700','The tens digit is 5, and 5 rounds up',
  ["A stadium holds 650 people. Round this to the nearest 100. Think about it.","The answer is 700. The tens digit is 5, and 5 rounds up. So 650 rounds to 700."]))
sl.append(mistake('Mistake 1: looking at the wrong digit',NL(580,590,1,[(583,'583',0.2,None)],le=5),
  'Many students may look at the tens digit 8 and write 590','For the nearest 10, look at the ones digit, which is 3','583 → 580',
  "Let's look at some common mistakes. Many students may look at the tens digit 8 and write 590. But for the nearest 10, we look at the ones digit, which is 3. So 583 rounds to 580."))
sl.append(mistake('Mistake 2: giving the nearest 10',NL(500,600,10,[(583,'583',0.2,None)],le=5),
  'Many students may write 580 when asked for the nearest 100','Nearest 100 means a number with 2 zeros on the end','583 → 600',
  "Many students may write 580 when asked for the nearest 100. But the nearest 100 must end in 2 zeros. The tens digit is 8, so round up. 583 rounds to 600."))
sl.append(mistake('Mistake 3: rounding a 5 down',NL(240,250,1,[(245,'245',0.2,None)],le=5),
  'Many students may round 245 down to 240','A 5 always rounds up','245 → 250',
  "Many students may round 245 down to 240. But when the digit is 5, we always round up. So 245 rounds to 250."))
sl.append(recap('Rounding to the nearest 10 and 100',['To the nearest 10, look at the ones digit','To the nearest 100, look at the tens digit','5 or more rounds up, less than 5 rounds down','Find the two numbers it sits between first'],
  "Let's recap. To round to the nearest 10, look at the ones digit. To round to the nearest 100, look at the tens digit. If the digit is 5 or more, round up. If it is less than 5, round down."))
