from p4eng import *
G=GREEN
sl=[]
M=lambda v:str(v).replace('-','−')
sl.append(title('Negative numbers','Using a thermometer',"Welcome to MathsStudio. Today we are learning about numbers below zero, using a thermometer."))
sl.append(std('learn','You already know counting back to 0',v_seq(['5','4','3','2','1','0'],arcs=[(i,i+1,'−1') for i in range(5)],arc_at=2.0,arc_step=0.8,item_step=0.4),
  [('The rule is take away 1',G),('What comes after 0? Let’s find out',INK)],["You already know how to count back to zero. 5, 4, 3, 2, 1, 0. The rule is take away 1. But what comes after 0? Let's find out."]))
sl.append(std('learn','Temperature on a thermometer',v_thermo(level=7,marks=[(7,'7°C',1.5)],hint=False),[('7°C is above 0, so it is warm',G),('Water freezes at 0°C',INK)],
  ["A thermometer measures temperature. This one shows 7 degrees Celsius. That is above 0, so it is warm. Water freezes at 0 degrees."]))
Q='What temperature does the thermometer show?'
sl.append(std('learn',Q,v_thermo(level=-6,hint=True),[('The red line is below 0. How cold is it?',INK)],
  ["Let's look at this thermometer. What temperature does it show? The red line is below zero. Let's find out how far below."]))
sl.append(std('learn',Q,v_thermo(level=-6,hint=True),[('Numbers below 0 are called negative numbers',INK),('We write a minus sign in front',G)],
  ["Numbers above zero are positive. Numbers below zero are called negative numbers, and we write a minus sign in front of them. Zero is in the middle."]))
sl.append(std('learn',Q,v_thermo(level=-6,marks=[(-6,'−6°C',3.5)]),[('Count down from 0: 1, 2, 3, 4, 5, 6',INK),('6 steps below 0 is −6°C',G)],
  ["Now count down from zero. 1, 2, 3, 4, 5, 6. The red line is 6 steps below zero. So the temperature is minus 6 degrees."]))
sl.append(std('learn','Which is colder: −2°C or −6°C?',v_thermo(level=-6,marks=[(-2,'−2°C',1.5),(-6,'−6°C',3.0)]),[('−6°C is further below 0',INK),('−6°C is colder than −2°C',G)],
  ["Now let's compare. Which is colder, minus 2 degrees or minus 6 degrees? Minus 6 is further below zero, so minus 6 degrees is colder."]))
sl.append(std('ex','It is 3°C and falls by 7°C',v_thermo(level=-4,start=3,move=6.5,marks=[(3,'3°C',1.0),(-4,'−4°C',7.5)]),[('3 steps down to 0, then 7 − 3 = 4 more steps',INK),('3 − 7 = −4°C',G)],
  ["Let's try one. It is 3 degrees, and it falls by 7 degrees. Count down. 3 steps get us to zero. We still have 4 more steps to go, 7 take away 3. That takes us to minus 4 degrees."]))
sl.append(std('ex','It is −5°C and rises by 8°C',v_thermo(level=3,start=-5,move=6.5,marks=[(-5,'−5°C',1.0),(3,'3°C',7.5)]),[('5 steps up to 0, then 8 − 5 = 3 more steps',INK),('−5 + 8 = 3°C',G)],
  ["Now it is minus 5 degrees, and it rises by 8 degrees. Count up. 5 steps get us to zero. We still have 3 more steps to go, 8 take away 5. That takes us to 3 degrees."]))
sl.append(std('turn','It is 4°C and falls by 9°C',v_thermo(level=-5,start=4,move='ta',marks=[(4,'4°C',0.5),(-5,'−5°C','ta')]),[('Answer: −5°C',G),('4 steps down to 0, then 9 − 4 = 5 more steps',INK),('4 − 9 = −5',G)],
  ["Now it's your turn. It is 4 degrees, and it falls by 9 degrees. What is the temperature now? Think about it.","The answer is minus 5 degrees. Did you get the same? 4 steps get us to zero. Then we go 5 more steps down, which is 9 take away 4. That makes minus 5."],think=True))
sl.append(std('turn','It is −7°C and rises by 4°C',v_thermo(level=-3,start=-7,move='ta',marks=[(-7,'−7°C',0.5),(-3,'−3°C','ta')]),[('Answer: −3°C',G),('Going up 4 steps from −7',INK),('−7 + 4 = −3',G)],
  ["Here is another one. It is minus 7 degrees, and it rises by 4 degrees. What is the temperature now? Think about it.","The answer is minus 3 degrees. We start at minus 7 and count up 4 steps. Minus 6, minus 5, minus 4, minus 3."],think=True))
sl.append(real('Winter weather','On a winter night it is −2°C. In the day it is 5°C. How many degrees warmer is the day?','−2 → 0 → 5','7 degrees','2 steps up to 0, then 5 more: 2 + 5 = 7',
  ["Negative numbers are useful in real life. On a winter night it is minus 2 degrees. In the day it is 5 degrees. How many degrees warmer is the day? Think about it.","The answer is 7 degrees. It is 2 steps up to zero, then 5 more steps. 2 plus 5 is 7."]))
sl.append(real('Freezer and fridge','A freezer is −20°C. A fridge is 4°C. How many degrees warmer is the fridge?','−20 → 0 → 4','24 degrees','20 steps up to 0, then 4 more: 20 + 4 = 24',
  ["A freezer is minus 20 degrees. A fridge is 4 degrees. How many degrees warmer is the fridge? Think about it.","The answer is 24 degrees. It is 20 steps up to zero, then 4 more steps. 20 plus 4 is 24."]))
sl.append(real('Two cold towns','One town is −9°C and another town is −3°C. Which town is colder?','−9°C or −3°C?','−9°C','−9 is further below 0, so it is colder',
  ["One town is minus 9 degrees and another town is minus 3 degrees. Which town is colder? Think about it.","The answer is minus 9 degrees. It is further below zero, so it is colder."]))
sl.append(real('Night falls','It is 6°C at 6 pm. By midnight it falls by 8°C. What is the temperature at midnight?','6 − 8 = ?','−2°C','6 steps down to 0, then 2 more: −2°C',
  ["It is 6 degrees at 6 pm. By midnight it falls by 8 degrees. What is the temperature at midnight? Think about it.","The answer is minus 2 degrees. 6 steps get us to zero, then 2 more steps go below zero. That is minus 2."]))
sl.append(mistake('Mistake 1: adding when it falls',v_thermo(level=2,marks=[(2,'2°C',0.3)]),
  'Many students may add and write 7 when 2°C falls by 5°C','Falling means going down the thermometer','2 − 5 = −3°C',
  "Let's look at some common mistakes. Many students may add and write 7 when it is 2 degrees and falls by 5. But falling means going down the thermometer. 2 take away 5 is minus 3 degrees."))
sl.append(mistake('Mistake 2: stopping at zero',v_thermo(level=-2,marks=[(3,'3°C',0.3),(-2,'−2°C',0.3)]),
  'Many students may stop at 0 when 3°C falls by 5°C','Zero is not the end: keep counting down','3 steps to 0, then 2 more: −2°C',
  "Many students may stop at zero when 3 degrees falls by 5. But zero is not the end. We keep counting down. 3 steps get us to zero, then 2 more steps. That is minus 2 degrees."))
sl.append(mistake('Mistake 3: thinking −8°C is warmer',v_thermo(level=-8,marks=[(-2,'−2°C',0.3),(-8,'−8°C',0.3)]),
  'Many students may say −8°C is warmer than −2°C because 8 is bigger','Below zero, the bigger the number, the colder it is','−8°C is colder than −2°C',
  "Many students may say minus 8 degrees is warmer than minus 2 degrees, because 8 is bigger. But below zero, the bigger the number, the colder it is. Minus 8 degrees is colder."))
sl.append(recap('Negative numbers and thermometers',['Numbers below zero are negative','Zero is in the middle of the thermometer','Count down through zero carefully','The further below zero, the colder'],
  "Let's recap. Numbers below zero are negative. Zero is in the middle of the thermometer. Count through zero carefully. And the further below zero, the colder it is."))
