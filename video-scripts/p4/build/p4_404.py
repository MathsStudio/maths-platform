from p4h import *
def L1():
    sl=[]
    sl.append(welcome('Comparing fractions','Fractions, decimals and percentages','how to tell which fraction is bigger'))
    sl.append(std('learn','Let’s remember: a fraction',v_bars([(4,3,'3/4',0.5)]),[],["Let's remember something first. A fraction shows equal parts of a whole. This bar is split into 4 equal parts, and 3 are shaded. That is 3/4."]))
    sl.append(std('learn','Let’s remember: the two numbers',ST(('3/4',G),('Top: how many parts are shaded',INK),('Bottom: how many equal parts altogether',INK),fs=70),[],["The top number says how many parts are shaded. The bottom number says how many equal parts there are altogether."]))
    Q='Which is bigger: 3/8 or 5/8?'
    sl.append(std('learn',Q,v_bars([(8,3,'3/8',0.5),(8,5,'5/8',2.0)]),[],["Let's compare 3/8 and 5/8. Here are two bars, both split into 8 equal parts. 3 parts are shaded on one, and 5 parts on the other."]))
    sl.append(std('learn',Q,v_bars([(8,3,'3/8',0.0),(8,5,'5/8',0.0)]),[('Same bottom number: the parts are the same size',INK),('5 parts is more than 3 parts, so 5/8 is bigger',G)],["The bottom numbers are the same, so the parts are the same size. Then we just compare the top numbers. 5 is more than 3, so 5/8 is bigger than 3/8."]))
    Q2='Which is bigger: 1/3 or 1/5?'
    sl.append(std('learn',Q2,v_bars([(3,1,'1/3',0.5),(5,1,'1/5',2.0)]),[],["Now let's compare 1/3 and 1/5. Both have 1 part shaded. But the first bar is split into 3 parts, and the second bar into 5 parts."]))
    sl.append(std('learn',Q2,v_bars([(3,1,'1/3',0.0),(5,1,'1/5',0.0)]),[('More parts means smaller parts',INK),('1/3 is bigger than 1/5',G)],["When a whole is split into more parts, each part is smaller. 3 parts are bigger than 5 parts, so 1/3 is bigger than 1/5."]))
    sl.append(std('ex','Which is bigger: 4/9 or 7/9?',ST('Same bottom number','4 is less than 7',('7/9 is bigger',G)),[],["Let's try another one. Which is bigger, 4/9 or 7/9? The bottom numbers are the same, so compare the top numbers. 7 is more than 4, so 7/9 is bigger."]))
    sl.append(std('ex','Which is bigger: 1/4 or 1/6?',ST('Both have 1 part','4 parts are bigger than 6 parts',('1/4 is bigger',G)),[],["Which is bigger, 1/4 or 1/6? Both have 1 part. The whole is split into fewer parts for 1/4, so each part is bigger. 1/4 is bigger."]))
    sl.append(std('turn','Which is bigger: 5/6 or 2/6?',ST('Same bottom number','5 is more than 2',y0=330),[('Answer: 5/6',G)],["Now it's your turn. Which is bigger, 5/6 or 2/6? Think about it.","The answer is 5/6. The bottom numbers are the same, and 5 is more than 2."],think=True))
    sl.append(std('turn','Which is bigger: 1/8 or 1/5?',ST('Both have 1 part','5 parts are bigger than 8 parts',y0=330),[('Answer: 1/5',G)],["Here is another one. Which is bigger, 1/8 or 1/5? Think about it.","The answer is 1/5. Splitting into 5 parts makes bigger parts than splitting into 8 parts."],think=True))
    sl.append(real2('Pizza','Mia ate 3/8 of a pizza and Sam ate 5/8 of the same size pizza. Who ate more?','3/8 or 5/8?','Sam','5/8 is bigger than 3/8'))
    sl.append(real2('Chocolate','Zara has 1/4 of a bar of chocolate. Ben has 1/6 of the same size bar. Who has more?','1/4 or 1/6?','Zara','1/4 is bigger than 1/6'))
    sl.append(real2('Water','A bottle is 7/10 full. Another identical bottle is 4/10 full. Which has more water?','7/10 or 4/10?','7/10','7 is more than 4'))
    sl.append(real2('Race','Ali ran 1/3 of a race. Jo ran 1/5 of the same race. Who ran further?','1/3 or 1/5?','Ali','1/3 is bigger than 1/5'))
    sl.append(mis2('Mistake 1: thinking a bigger bottom number is bigger',v_bars([(3,1,'1/3',0.0),(5,1,'1/5',0.0)]),'Many students may say 1/5 is bigger because 5 is bigger than 3','More parts means smaller parts','1/3 is bigger',"Let's look at some common mistakes. Many students may say 1/5 is bigger, because 5 is bigger than 3. But more parts means smaller parts. So 1/3 is bigger."))
    sl.append(mis2('Mistake 2: comparing the bottom numbers',v_bars([(8,3,'3/8',0.0),(8,5,'5/8',0.0)]),'Many students may say 3/8 and 5/8 are equal because both have 8','Compare the top numbers when the bottoms are the same','5/8 is bigger',"Many students may say 3/8 and 5/8 are equal, because both have an 8. But when the bottoms are the same, we compare the top numbers. So 5/8 is bigger."))
    sl.append(mis2('Mistake 3: parts that are not equal',ST('A fraction needs equal parts'),'Many students may count parts that are not equal in size','Fractions are only fair when the parts are equal','Check the parts are equal',"Many students may count parts that are not equal in size. But fractions only work when all the parts are equal. Always check this first."))
    sl.append(mk_recap('Comparing fractions',['The top number counts the shaded parts','With the same bottom number, compare the top numbers','With the same top number, more parts means smaller parts','Parts must be equal in size'],"The top number counts the shaded parts. If the bottom numbers are the same, compare the top numbers. If the top numbers are the same, more parts means smaller parts. And the parts must be equal in size."))
    return sl
def L2():
    sl=[]
    sl.append(welcome('Fractions, decimals and percentages','Fractions, decimals and percentages','that a half, 0.5 and 50% are the same amount'))
    sl.append(std('learn','Let’s remember: tenths',ST(('1/10 = 0.1',G),('1 part out of 10',INK)),[],["Let's remember something first. 1/10 is 1 part out of 10, and we write it as the decimal 0.1."]))
    sl.append(std('learn','Let’s remember: percent',ST(('% means out of 100',G),('50% = 50 out of 100',INK)),[],["The word percent means out of 100. So 50 percent is 50 out of 100."]))
    Q='Write 1/2 as a decimal and a percentage'
    sl.append(std('learn',Q,v_bars([(2,1,'1/2',0.5)]),[('1 part out of 2 equal parts',INK)],["Let's look at 1/2. The whole is split into 2 equal parts, and 1 is shaded. That is half."]))
    sl.append(std('learn',Q,v_table(['Fraction','Decimal','Percentage'],[('1/2','0.5','50%')],at=0.5,cw=460),[('A half is 0.5 and 50%',G)],["A half is the same as the decimal 0.5, and the same as 50 percent. They are three ways to write the same amount."]))
    sl.append(std('learn','What about 1/4?',v_table(['Fraction','Decimal','Percentage'],[('1/2','0.5','50%'),('1/4','0.25','25%')],at=0.5,cw=460),[('A quarter is 0.25 and 25%',G)],["A quarter is half of a half. It is 0.25, and 25 percent. 25 out of 100."]))
    sl.append(std('learn','What about 3/4?',v_table(['Fraction','Decimal','Percentage'],[('1/2','0.5','50%'),('1/4','0.25','25%'),('3/4','0.75','75%')],at=0.3,cw=460),[('Three quarters is 0.75 and 75%',G)],["Three quarters is 3 times a quarter. That is 0.75, and 75 percent."]))
    sl.append(std('ex','Write 1/10 as a decimal and a percentage',ST('1/10 = 0.1','1/10 = 10 out of 100',('1/10 = 0.1 = 10%',G)),[],["Let's try another one. Write 1/10 as a decimal and a percentage. 1/10 is 0.1. It is also 10 out of 100, which is 10 percent."]))
    sl.append(std('ex','Write 1/5 as a decimal and a percentage',ST('5 × 2 = 10','1/5 = 2/10',('1/5 = 0.2 = 20%',G)),[],["Write 1/5 as a decimal and a percentage. 1/5 is the same as 2/10, which is 0.2. That is 20 percent."]))
    sl.append(std('turn','Write 7/10 as a decimal and a percentage',ST('7/10 = 0.7','7/10 = 70 out of 100',y0=330),[('Answer: 0.7 and 70%',G)],["Now it's your turn. Write 7/10 as a decimal and a percentage. Think about it.","The answer is 0.7 and 70 percent."],think=True))
    sl.append(std('turn','Which fraction is the same as 25%?',ST('25% = 25 out of 100','25% = 0.25',y0=330),[('Answer: 1/4',G)],["Here is another one. Which fraction is the same as 25 percent? Think about it.","The answer is 1/4. 25 percent is 0.25, which is a quarter."],think=True))
    sl.append(real2('Battery','A phone battery shows 50%. What fraction of the battery is left?','50% = ?','1/2','50 out of 100 is half'))
    sl.append(real2('Sale','A shop has 25% off. What fraction is taken off the price?','25% = ?','1/4','25 out of 100 is a quarter'))
    sl.append(real2('Drink','A glass holds 1/2 a litre. Write this as a decimal.','1/2 = ?','0.5 litres','A half is 0.5'))
    sl.append(real2('Apples','Jo ate 3/4 of an apple. What percentage did she eat?','3/4 = ?','75%','Three quarters is 75 out of 100'))
    sl.append(mis2('Mistake 1: joining the digits',ST('1/2','Not 1.2'),'Many students may write 1/2 as the decimal 1.2','1/2 is one half, which is 0.5','1/2 = 0.5',"Let's look at some common mistakes. Many students may write 1/2 as the decimal 1.2. But 1.2 is more than 1. One half is 0.5."))
    sl.append(mis2('Mistake 2: misplacing the decimal point',ST('25%','Out of 100'),'Many students may write 25% as 2.5','25% is 25 out of 100, which is 0.25','25% = 0.25',"Many students may write 25 percent as 2.5. But 25 percent is 25 out of 100, which is 0.25."))
    sl.append(mis2('Mistake 3: joining the digits again',ST('3/4','Not 3.4'),'Many students may write 3/4 as the decimal 3.4','3/4 is less than 1, so it is 0.75','3/4 = 0.75',"Many students may write 3/4 as the decimal 3.4. But 3/4 is less than 1, so it must be 0.75."))
    sl.append(mk_recap('Fractions, decimals and percentages',['1/2 = 0.5 = 50%','1/4 = 0.25 = 25%','3/4 = 0.75 = 75%','Percent means out of 100'],"A half is 0.5 and 50 percent. A quarter is 0.25 and 25 percent. Three quarters is 0.75 and 75 percent. Percent means out of 100."))
    return sl
def L3():
    sl=[]
    sl.append(welcome('Fractions on a number line','Fractions, decimals and percentages','how to place fractions between 0 and 1 on a number line'))
    sl.append(std('learn','Let’s remember: 0 to 1',v_fline(1),[('The line from 0 to 1 is one whole',INK)],["Let's remember something first. The space between 0 and 1 is one whole."]))
    sl.append(std('learn','Let’s remember: equal parts',v_fline(4),[('4 equal parts: quarters',INK)],["We can split the whole into equal parts. Here it is split into 4 equal parts. Each part is a quarter."]))
    Q='Where is 3/4 on the number line?'
    sl.append(std('learn',Q,v_fline(4),[('Count the quarters from 0',INK)],["Let's find 3/4. The line is split into quarters. We count the quarters from 0."]))
    sl.append(std('learn',Q,v_fline(4,[(3,'3/4',1.5)],at=0.0),[('3/4 is 3 steps from 0',G)],["1 quarter, 2 quarters, 3 quarters. 3/4 is 3 steps from 0."]))
    sl.append(std('learn','Where is 1/2?',v_fline(4,[(2,'1/2 = 2/4',1.5)],at=0.0),[('1/2 is the same as 2/4',G)],["Now let's find 1/2. It is halfway between 0 and 1. That is the same place as 2/4."]))
    sl.append(std('learn','Put them in order',v_fline(4,[(1,'1/4',0.8),(2,'1/2',1.8),(3,'3/4',2.8)],at=0.0),[('1/4, 1/2, 3/4',G),('Fractions get bigger as we move right',INK)],["Reading from left to right, the order is 1/4, 1/2, 3/4. Fractions get bigger as we move to the right."]))
    sl.append(std('ex','Order 5/8, 1/8 and 3/8',v_fline(8,[(1,'1/8',1.0),(3,'3/8',2.0),(5,'5/8',3.0)],at=0.0),[('1/8, 3/8, 5/8',G)],["Let's try another one. Order 5/8, 1/8 and 3/8. On a line split into eighths, 1/8 comes first, then 3/8, then 5/8."]))
    sl.append(std('ex','Where is 2/3?',v_fline(3,[(2,'2/3',1.5)],at=0.0),[('2 steps of 1/3 from 0',G)],["Where is 2/3? The line is split into 3 equal parts. 2/3 is 2 steps from 0."]))
    sl.append(std('turn','Order 3/5, 1/5 and 4/5',v_fline(5,[(1,'1/5','ta'),(3,'3/5','ta'),(4,'4/5','ta')]),[('Answer: 1/5, 3/5, 4/5',G)],["Now it's your turn. Order 3/5, 1/5 and 4/5, from smallest to biggest. Think about it.","The answer is 1/5, 3/5, 4/5."],think=True))
    sl.append(std('turn','Which is bigger: 2/4 or 3/4?',v_fline(4,[(2,'2/4','ta'),(3,'3/4','ta')]),[('Answer: 3/4',G)],["Here is another one. Which is bigger, 2/4 or 3/4? Think about it.","The answer is 3/4, because it is further to the right."],think=True))
    sl.append(real2('Race track','A track is 1 whole lap. Ali has run 3/4 of the lap. Is he past the halfway point?','3/4 or 1/2?','Yes','3/4 is further along than 1/2'))
    sl.append(real2('Fuel','A fuel gauge shows 1/4, 1/2 or 3/4. Which shows the most fuel?','1/4, 1/2, 3/4?','3/4','3/4 is furthest to the right'))
    sl.append(real2('Ribbon','A ribbon is cut into 5 equal pieces. Mia takes 2 pieces. What fraction is that?','2 of 5 pieces','2/5','2 parts out of 5 equal parts'))
    sl.append(real2('Reading','Ben has read 3/8 of a book and Jo has read 5/8 of the same book. Who has read more?','3/8 or 5/8?','Jo','5/8 is further to the right'))
    sl.append(mis2('Mistake 1: counting 0 as a part',v_fline(4),'Many students may put 3/4 at the third mark, counting 0','Count the steps from 0, not the marks','3/4 is 3 steps',"Let's look at some common mistakes. Many students may put 3/4 at the third mark and count 0 as a mark. But we count the steps from 0. 3/4 is 3 steps from 0."))
    sl.append(mis2('Mistake 2: unequal parts',ST('Equal parts only'),'Many students may split the line into parts that are not equal','Each part must be the same size','Split equally first',"Many students may split the line into parts that are not equal. But each part must be the same size. Always split equally first."))
    sl.append(mis2('Mistake 3: ordering by the bottom number',v_fline(8,[(1,'1/8',0.0),(3,'3/8',0.0),(5,'5/8',0.0)],at=0.0),'Many students may think the order is wrong because all the bottoms are 8','With equal bottoms, compare the tops','1/8, 3/8, 5/8',"Many students may be unsure how to order fractions with the same bottom number. But when the bottoms are the same, we compare the tops. The order is 1/8, 3/8, 5/8."))
    sl.append(mk_recap('Fractions on a number line',['0 to 1 is one whole','Split the whole into equal parts','Count the steps from 0','Fractions get bigger as we move right'],"The line from 0 to 1 is one whole. Split it into equal parts. Count the steps from 0. Fractions get bigger as we move to the right."))
    return sl
def L4():
    sl=[]
    sl.append(welcome('Fractions of an amount','Fractions, decimals and percentages','how to find a fraction of a number by dividing'))
    sl.append(std('learn','Let’s remember: sharing',ST(('12 ÷ 3 = 4',G),('Share 12 into 3 equal groups',INK)),[],["Let's remember something first. If we share 12 into 3 equal groups, there are 4 in each group. 12 divided by 3 is 4."]))
    sl.append(std('learn','Let’s remember: a half',ST(('Half of 10 = 5',G),('10 ÷ 2 = 5',INK)),[],["Finding a half is the same as dividing by 2. Half of 10 is 5."]))
    Q='What is 1/4 of 20?'
    sl.append(std('learn',Q,ST('The bottom number is 4',('Divide 20 into 4 equal groups',b.BLUE)),[],["Let's find 1/4 of 20. The bottom number is 4, so we divide 20 into 4 equal groups."]))
    sl.append(std('learn',Q,ST('20 ÷ 4 = 5',('1/4 of 20 = 5',G)),[],["20 divided by 4 is 5. So 1/4 of 20 is 5."]))
    sl.append(std('learn','What is 3/4 of 20?',ST('1/4 of 20 = 5',('3 quarters = 3 × 5',b.BLUE)),[],["Now what is 3/4 of 20? We know 1/4 of 20 is 5. 3/4 is 3 of those groups."]))
    sl.append(std('learn','What is 3/4 of 20?',ST('20 ÷ 4 = 5','3 × 5 = 15',('3/4 of 20 = 15',G)),[],["3 times 5 is 15. So 3/4 of 20 is 15. Divide by the bottom number, then multiply by the top number."]))
    sl.append(std('ex','What is 1/5 of 30?',ST('30 ÷ 5 = 6',('1/5 of 30 = 6',G)),[],["Let's try another one. What is 1/5 of 30? Divide 30 by 5. That is 6. So 1/5 of 30 is 6."]))
    sl.append(std('ex','What is 3/8 of 24?',ST('24 ÷ 8 = 3','3 × 3 = 9',('3/8 of 24 = 9',G)),[],["What is 3/8 of 24? Divide 24 by 8. That is 3. Then multiply by 3, which is 9. The answer is 9."]))
    sl.append(std('turn','What is 1/10 of 60?',ST('60 ÷ 10 = 6',y0=330),[('Answer: 6',G)],["Now it's your turn. What is 1/10 of 60? Think about it.","The answer is 6. 60 divided by 10 is 6."],think=True))
    sl.append(std('turn','What is 2/3 of 18?',ST('18 ÷ 3 = 6','2 × 6 = 12',y0=330),[('Answer: 12',G)],["Here is another one. What is 2/3 of 18? Think about it.","The answer is 12. 18 divided by 3 is 6, and 2 times 6 is 12."],think=True))
    sl.append(real2('Stickers','Mia has 20 stickers and gives 1/4 of them to her friend. How many does she give away?','1/4 of 20 = ?','5','20 ÷ 4 = 5'))
    sl.append(real2('Money','Ali has £24 and spends 1/3 of it. How much does he spend?','1/3 of 24 = ?','£8','24 ÷ 3 = 8'))
    sl.append(real2('Class','There are 28 pupils in a class and 3/4 of them have a pet. How many have a pet?','3/4 of 28 = ?','21','28 ÷ 4 = 7, then 3 × 7 = 21'))
    sl.append(real2('Sweets','A bag has 40 sweets. 1/5 of them are red. How many are red?','1/5 of 40 = ?','8','40 ÷ 5 = 8'))
    sl.append(mis2('Mistake 1: multiplying by the bottom number',ST('1/4 of 20','20 × 4 = 80'),'Many students may multiply 20 by 4 and write 80','The bottom number tells us to divide','20 ÷ 4 = 5',"Let's look at some common mistakes. Many students may multiply 20 by 4 and write 80. But the bottom number tells us to divide. 20 divided by 4 is 5."))
    sl.append(mis2('Mistake 2: forgetting the top number',ST('3/4 of 20','20 ÷ 4 = 5'),'Many students may stop at 5 for 3/4 of 20','Multiply by the top number, 3','3 × 5 = 15',"Many students may stop at 5 when finding 3/4 of 20. But we must multiply by the top number, 3. 3 times 5 is 15."))
    sl.append(mis2('Mistake 3: dividing by the top number',ST('3/4 of 20','20 ÷ 3?'),'Many students may divide by the top number, 3','Divide by the bottom number, 4','20 ÷ 4 = 5, then × 3',"Many students may divide by the top number, 3. But we divide by the bottom number, 4. 20 divided by 4 is 5, then we multiply by 3."))
    sl.append(mk_recap('Fractions of an amount',['Divide by the bottom number','Multiply by the top number','A unit fraction like 1/4 just needs the division','Check the answer is smaller than the whole amount'],"Divide by the bottom number. Multiply by the top number. A unit fraction like 1/4 only needs the division. And check that the answer is smaller than the whole amount."))
    return sl
