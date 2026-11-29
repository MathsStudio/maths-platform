from p4eng import *
G=GREEN
def A(i,j,l): return (i,j,l)
Q='Find the rule: 7, 10, 13, 16, ?'
sl=[]
sl.append(title('Number patterns','and finding the rule',"Welcome to MathsStudio. Today we are learning how to use number patterns to work out what comes next."))
sl.append(std('learn','You already know counting in 2s',v_seq(['2','4','6','8'],arcs=[A(0,1,'+2'),A(1,2,'+2'),A(2,3,'+2')],arc_at=2.5),
  [('Each number is 2 more than the one before',G)],["You already know how to count in twos. 2, 4, 6, 8. Each number is 2 more than the one before it. That jump is called the rule."]))
sl.append(std('learn','You already know counting in 10s',v_seq(['10','20','30','40'],arcs=[A(0,1,'+10'),A(1,2,'+10'),A(2,3,'+10')],arc_at=2.5),
  [('The rule is add 10',G),('This year we use bigger jumps: 3, 4, 25 and 100',INK)],["You can also count in tens. 10, 20, 30, 40. The rule is add 10. This year we will use bigger jumps, like 3, 4, 25 and 100."]))
sl.append(std('learn',Q,v_seq(['7','10','13','16','?'],hidden=(4,)),
  [('What comes next?',INK)],["Let's look at this pattern. 7, 10, 13, 16, and then a question mark. What number comes next? To find out, we need to find the rule."]))
sl.append(std('learn',Q,v_seq(['7','10','13','16','?'],hidden=(4,),arcs=[A(0,1,'+3')],item_at=0.1,item_step=0.05,arc_at=1.5),
  [('Step 1: look at the first two numbers',INK),('10 − 7 = 3',G)],["Start with the first two numbers. 10 take away 7 is 3. So the pattern goes up by 3."]))
sl.append(std('learn',Q,v_seq(['7','10','13','16','?'],hidden=(4,),arcs=[A(0,1,'+3'),A(1,2,'+3'),A(2,3,'+3')],item_at=0.1,item_step=0.05,arc_at=1.0,arc_step=1.8),
  [('Step 2: check every pair',INK),('13 − 10 = 3   16 − 13 = 3',G),('Every jump is 3. The rule is add 3',G)],["Now check the other pairs. 13 take away 10 is 3. 16 take away 13 is 3. Every jump is the same, so the rule is add 3."]))
sl.append(std('learn',Q,v_seq(['7','10','13','16','19'],arcs=[A(0,1,'+3'),A(1,2,'+3'),A(2,3,'+3'),A(3,4,'+3')],item_at=0.1,item_step=0.05,arc_at=0.1,arc_step=0.1),
  [('Step 3: use the rule',INK),('16 + 3 = 19',G),('The next number is 19',G)],["Finally, use the rule to carry on. 16 plus 3 is 19. The next number in the pattern is 19."]))
sl.append(std('ex','Find the rule: 40, 36, 32, 28, ?',v_seq(['40','36','32','28','24'],arcs=[A(0,1,'−4'),A(1,2,'−4'),A(2,3,'−4'),A(3,4,'−4')],arc_at=3.0,arc_step=1.2),
  [('40 − 36 = 4, so the rule is take away 4',INK),('28 − 4 = 24',G)],["Let's try another one. 40, 36, 32, 28. The numbers are getting smaller, so the pattern goes down. 40 take away 36 is 4, so the rule is take away 4. 28 take away 4 is 24."]))
sl.append(std('ex','Find the rule: 350, 450, 550, ?',v_seq(['350','450','550','650'],arcs=[A(0,1,'+100'),A(1,2,'+100'),A(2,3,'+100')],arc_at=2.5,arc_step=1.2,fs=104),
  [('450 − 350 = 100, so the rule is add 100',INK),('550 + 100 = 650',G)],["Here is one with bigger numbers. 350, 450, 550. 450 take away 350 is 100, so the rule is add 100. 550 plus 100 is 650."]))
sl.append(std('turn','Find the missing number: 9, 13, 17, ?, 25',v_seq(['9','13','17','?','25'],hidden=(3,),answers={3:'21'}),
  [('Answer: 21',G),('13 − 9 = 4, so the rule is add 4',INK),('17 + 4 = 21 and 21 + 4 = 25',G)],
  ["Now it's your turn. Find the missing number. 9, 13, 17, question mark, 25. Think about it.","The answer is 21. Did you get the same? The jump from 9 to 13 is 4, so the rule is add 4. 17 plus 4 is 21. Check: 21 plus 4 is 25."],think=True))
sl.append(std('turn','Find the missing number: 175, 200, ?, 250',v_seq(['175','200','?','250'],hidden=(2,),fs=104,answers={2:'225'}),
  [('Answer: 225',G),('200 − 175 = 25, so the rule is add 25',INK),('200 + 25 = 225 and 225 + 25 = 250',G)],
  ["Here is another one. 175, 200, question mark, 250. Think about it.","The answer is 225. The jump from 175 to 200 is 25, so the rule is add 25. 200 plus 25 is 225. Check: 225 plus 25 is 250."],think=True))
sl.append(real('Saving money','Ella saves the same amount every week. She has £5, then £8, then £11. How much will she have next week?','5, 8, 11, ?','£14','The rule is add 3, so £11 + £3 = £14',
  ["Numbers patterns are useful in real life. Ella saves the same amount every week. She has 5 pounds, then 8 pounds, then 11 pounds. How much will she have next week? Think about it.","The answer is 14 pounds. The jump is 3 pounds each week. 11 plus 3 is 14."]))
sl.append(real('Sweets in a jar','A jar has 90 sweets. Every day 4 sweets are eaten. The jar has 90, then 86, then 82 sweets. How many will be left the next day?','90, 86, 82, ?','78 sweets','The rule is take away 4, so 82 − 4 = 78',
  ["A jar has 90 sweets. Every day 4 sweets are eaten. The jar has 90, then 86, then 82 sweets. How many will be left the next day? Think about it.","The answer is 78 sweets. The pattern goes down by 4 each day. 82 take away 4 is 78."]))
sl.append(real('Packs of stickers','Each pack holds 25 stickers. How many stickers are in 1 pack, 2 packs, 3 packs and 4 packs?','25, 50, 75, ?','100 stickers','The rule is add 25, so 75 + 25 = 100',
  ["Each pack holds 25 stickers. 1 pack has 25 stickers, 2 packs have 50, and 3 packs have 75. How many stickers are in 4 packs? Think about it.","The answer is 100 stickers. The rule is add 25. 75 plus 25 is 100."]))
sl.append(real('Saving pence','A piggy bank gets 100p every day. After 1 day there is 100p, after 2 days 200p, after 3 days 300p. How much is there after 4 days?','100, 200, 300, ?','400p','The rule is add 100, so 300 + 100 = 400',
  ["A piggy bank gets 100 pence every day. After 1 day there is 100 pence, after 2 days 200 pence, after 3 days 300 pence. How much is there after 4 days? Think about it.","The answer is 400 pence. The rule is add 100. 300 plus 100 is 400."]))
sl.append(mistake('Mistake 1: adding when the pattern goes down',v_seq(['50','46','42','?'],hidden=(3,),y=470),
  'Many students may add 4 and write 46','The numbers are getting smaller, so take away 4','42 − 4 = 38',
  "Let's look at some common mistakes. Many students may add 4 and write 46. But the numbers are getting smaller, so the rule is take away 4. 42 take away 4 is 38."))
sl.append(mistake('Mistake 2: using the whole gap as one jump',v_seq(['8','?','16'],hidden=(1,),y=470),
  'Many students may say the rule is add 8','There are 2 jumps from 8 to 16, so halve the gap: 8 ÷ 2 = 4','The rule is add 4, so the missing number is 12',
  "Many students may say the rule is add 8, because 16 take away 8 is 8. But there are 2 jumps between 8 and 16, so we share the gap. 8 divided by 2 is 4. The rule is add 4, so the missing number is 12."))
sl.append(mistake('Mistake 3: adding the wrong jump',v_seq(['25','50','75','?'],hidden=(3,),y=470),
  'Many students may add 20 and write 95','Check the jump: 50 − 25 = 25, not 20','75 + 25 = 100',
  "Many students may add 20 and write 95. Always check the jump between the numbers. 50 take away 25 is 25, not 20. So the rule is add 25, and 75 plus 25 is 100."))
sl.append(recap('Number patterns',['Find the jump between each pair of numbers','Check that every jump is the same','Use the rule to find the next number','Going down? Take away the jump'],
  "Let's recap. Find the jump between each pair of numbers. Check that every jump is the same. Use the rule to find the next number. And if the numbers are going down, take away the jump."))
