from p4h import *
def L1():
    sl=[]
    sl.append(welcome('Working out change','Money','how to work out change from £1, £2, £5 and £10'))
    sl.append(std('learn','Let’s remember: pence and pounds',ST(('100p = £1',G),('70p + 30p = 100p',INK)),[],["Let's remember something first. 100 pence make 1 pound. 70 pence and 30 pence make 100 pence, which is 1 pound."]))
    sl.append(std('learn','Let’s remember: counting on',ST(('£3.60 → £4',INK),('40p',G)),[],["To find how far it is to the next pound, think about what is left. From £3.60 to £4 is 40 pence."]))
    Q='What is the change from £5?'
    sl.append(std('learn',Q,v_money(['£5']),[('Toy costs £3.60. You pay £5.',INK)],["Let's work out the change. The toy costs £3.60, and we pay with a £5 note. The change is the money we get back."]))
    sl.append(std('learn',Q,ST('£3.60 → £4.00','Count on 40p',fs=84),[],["We count on from the price. From £3.60 to £4.00 is 40 pence."]))
    sl.append(std('learn',Q,ST('£3.60 → £4.00 = 40p','£4.00 → £5.00 = £1.00',fs=76),[],["Then from £4.00 to £5.00 is 1 pound."]))
    sl.append(std('learn',Q,ST('40p + £1.00','= £1.40',('Change: £1.40',G)),[],["We add the two amounts. 40 pence plus 1 pound is £1.40. The change is £1.40."]))
    sl.append(std('ex','A drink costs £1.25. You pay £2. What is the change?',ST('£1.25 → £1.50 = 25p','£1.50 → £2.00 = 50p',('Change: 75p',G),fs=76),[],["Let's try another one. A drink costs £1.25 and we pay £2. From £1.25 to £1.50 is 25 pence. From £1.50 to £2.00 is 50 pence. 25 plus 50 is 75. The change is 75 pence."]))
    sl.append(std('ex','What is the change from £10?',ST('Book £6.50, pay £10','£6.50 → £7.00 = 50p','£7.00 → £10.00 = £3.00',('Change: £3.50',G),fs=76),[],["A book costs £6.50 and we pay £10. From £6.50 to £7.00 is 50 pence. From £7.00 to £10.00 is 3 pounds. So the change is £3.50."]))
    sl.append(std('turn','A bag costs £4.20. You pay £5. What is the change?',ST('£4.20 → £5.00',y0=330),[('Answer: 80p',G)],["Now it's your turn. A bag costs £4.20 and we pay £5. What is the change? Think about it.","The answer is 80 pence. From £4.20 to £5.00 is 80 pence."],think=True))
    sl.append(std('turn','A hat costs £7.40. You pay £10. What is the change?',ST('£7.40 → £8.00 = 60p','£8.00 → £10.00 = £2.00',y0=330,fs=70),[('Answer: £2.60',G)],["Here is another one. A hat costs £7.40 and we pay £10. What is the change? Think about it.","The answer is £2.60. 60 pence plus 2 pounds."],think=True))
    sl.append(real2('Sweets','Sweets cost 85p. You pay £1. What is your change?','£1.00 − 85p = ?','15p','85p → 90p is 5p, and 90p → £1 is 10p'))
    sl.append(real2('Ice cream','An ice cream costs £1.70. You pay £2. What is your change?','£2.00 − £1.70 = ?','30p','£1.70 → £2.00 is 30p'))
    sl.append(real2('Cinema','A ticket costs £8.50. You pay £10. What is your change?','£10 − £8.50 = ?','£1.50','£8.50 → £9 is 50p, and £9 → £10 is £1'))
    sl.append(real2('Notebook','A notebook costs £3.20. You pay £5. What is your change?','£5 − £3.20 = ?','£1.80','£3.20 → £4 is 80p, and £4 → £5 is £1'))
    sl.append(mis2('Mistake 1: taking the wrong way round',ST('£5.00 − £3.60'),'Many students may write the change as £2.40','Count on carefully: 40p to £4, then £1 to £5','Change: £1.40',"Let's look at some common mistakes. Many students may write the change as £2.40, by taking the pence the wrong way round. But we count on: 40 pence to £4, then 1 pound to £5. The change is £1.40."))
    sl.append(mis2('Mistake 2: forgetting the pence',ST('£3.60 → £5.00'),'Many students may only count the pounds and write £1','Do not forget the 40p','Change: £1.40',"Many students may only count the pounds and write £1. But we must not forget the 40 pence. The change is £1.40."))
    sl.append(mis2('Mistake 3: writing money wrongly',ST('£1.40'),'Many students may write the change as £1.4','Money has 2 digits after the point','£1.40',"Many students may write the change as £1.4. But money always has 2 digits after the point. We write £1.40."))
    sl.append(mk_recap('Working out change',['Change is the money you get back','Count on from the price to the next pound','Then count on to the amount you paid','Add the amounts together'],"Change is the money you get back. Count on from the price to the next pound. Then count on to the amount you paid. Add the amounts together."))
    return sl
def L2():
    sl=[]
    sl.append(welcome('Making amounts','Money','how different coins and notes can make the same total'))
    sl.append(std('learn','Let’s remember: coins',v_money(['1p','2p','5p','10p','20p','50p','£1','£2'],per=4,y=450),[],["Let's remember our coins. We have 1p, 2p, 5p, 10p, 20p, 50p, 1 pound and 2 pounds."]))
    sl.append(std('learn','Let’s remember: notes',v_money(['£5','£10','£20']),[],["And we have notes. We have 5 pound, 10 pound and 20 pound notes."]))
    Q='Make £1.20 in different ways'
    sl.append(std('learn',Q,v_money(['£1','20p']),[('£1 + 20p = £1.20',G)],["Let's make £1.20. One way is 1 pound and 20 pence. That is £1.20."]))
    sl.append(std('learn',Q,v_money(['50p','50p','20p']),[('50p + 50p + 20p = £1.20',G)],["Here is another way. 50 pence, 50 pence and 20 pence. 50 plus 50 is 100, plus 20 is 120 pence, which is £1.20."]))
    sl.append(std('learn',Q,v_money(['20p','20p','20p','20p','20p','20p']),[('6 × 20p = £1.20',G)],["And another way. Six 20 pence coins. 6 times 20 is 120 pence, which is £1.20."]))
    sl.append(std('learn',Q,ST('Different coins, same total',('Always check by adding',b.BLUE)),[],["Different coins can make the same total. We always check by adding up."]))
    sl.append(std('ex','Make £5 using notes and coins',v_money(['£2','£2','£1']),[('£2 + £2 + £1 = £5',G)],["Let's try another one. Make 5 pounds. We can use 2 pounds, 2 pounds and 1 pound. That makes £5."]))
    sl.append(std('ex','Make 75p',v_money(['50p','20p','5p']),[('50p + 20p + 5p = 75p',G)],["Make 75 pence. We can use 50 pence, 20 pence and 5 pence. 50 plus 20 is 70, plus 5 is 75."]))
    sl.append(std('turn','Make £10 using two notes',v_money(['£5','£5'],at0=1e9),[('Answer: £5 + £5',G)],["Now it's your turn. Make 10 pounds using two notes. Think about it.","The answer is a 5 pound note and another 5 pound note."],think=True))
    sl.append(std('turn','Make 90p using four coins',v_money(['50p','20p','10p','10p'],at0=1e9),[('Answer: 50p + 20p + 10p + 10p',G)],["Here is another one. Make 90 pence using four coins. Think about it.","One answer is 50, 20, 10 and 10 pence. 50 plus 20 is 70, plus 10 is 80, plus 10 is 90."],think=True))
    sl.append(real2('Vending machine','A snack costs 60p. Which coins can you use?','60p = ?','50p + 10p','50 + 10 = 60. Other ways are also fine'))
    sl.append(real2('Bus fare','A bus fare is £2.50. Which coins can you use?','£2.50 = ?','£2 + 50p','2 pounds plus 50 pence'))
    sl.append(real2('Pocket money','Jo gets £5 pocket money. Which notes and coins could Jo get?','£5 = ?','£2 + £2 + £1','Different coins can make the same total'))
    sl.append(real2('Toy','A toy costs 80p. Which coins make 80p?','80p = ?','50p + 20p + 10p','50 + 20 + 10 = 80'))
    sl.append(mis2('Mistake 1: using the wrong value',v_money(['50p','20p','20p']),'Many students may count the 50p, 20p and 20p as 90p','Add carefully: 50 + 20 + 20 = 90','Check each coin',"Let's look at some common mistakes. Many students may add coins wrongly. For 50p, 20p and 20p, the total is 90 pence. Check each coin's value carefully."))
    sl.append(mis2('Mistake 2: mixing pounds and pence',ST('£2 + 50p'),'Many students may add £2 and 50p and write 52','Change to the same unit: £2 is 200p','200p + 50p = 250p',"Many students may add 2 pounds and 50 pence and write 52. But pounds and pence are different. £2 is 200 pence, so the total is 250 pence, or £2.50."))
    sl.append(mis2('Mistake 3: not checking the total',ST('Add up the coins','Is it the right total?'),'Many students may stop without checking the total','Always add up to check','Check by adding',"Many students may stop without checking the total. But we should always add up the coins to check."))
    sl.append(mk_recap('Making amounts',['Different coins can make the same total','Use pence for coins and pounds for notes','100p = £1','Always add up to check'],"Different coins can make the same total. 100 pence make 1 pound. Always add up to check."))
    return sl
def L3():
    sl=[]
    sl.append(welcome('Best buy','Money','how to compare prices to see which is cheaper'))
    sl.append(std('learn','Let’s remember: comparing pounds',ST(('£4 is more than £3',G)),[],["Let's remember something first. When we compare prices, we look at the pounds first. £4 is more than £3."]))
    sl.append(std('learn','Let’s remember: comparing pence',ST(('65p is less than 70p',G)),[],["If the pounds are the same, we look at the pence. 65 pence is less than 70 pence."]))
    Q='Which is cheaper: £2.35 or £2.53?'
    sl.append(std('learn',Q,ST('£2.35','£2.53'),[('Pounds first: both are £2',INK)],["Let's compare £2.35 and £2.53. First compare the pounds. Both are 2 pounds."]))
    sl.append(std('learn',Q,ST('£2.35','£2.53',('35p is less than 53p',INK)),[('£2.35 is cheaper',G)],["Now compare the pence. 35 pence is less than 53 pence. So £2.35 is cheaper."]))
    Q2='Which is the better buy: 4 apples for £2.00 or 6 apples for £2.40?'
    sl.append(std('learn',Q2,ST('Find the cost of 1 apple',fs=76),[],["Sometimes the amounts are different. Which is the better buy, 4 apples for £2.00, or 6 apples for £2.40? We find the cost of 1 apple each time."]))
    sl.append(std('learn',Q2,ST('£2.00 ÷ 4 = 50p each','£2.40 ÷ 6 = 40p each',('6 apples is the better buy',G),fs=70),[],["£2.00 divided by 4 is 50 pence each. £2.40 divided by 6 is 40 pence each. 40 pence is cheaper, so 6 apples is the better buy."]))
    sl.append(std('ex','Which is cheaper: £3.45 or £3.54?',ST('Both £3','45p is less than 54p',('£3.45 is cheaper',G)),[],["Let's try another one. Which is cheaper, £3.45 or £3.54? Both are 3 pounds. 45 pence is less than 54 pence. So £3.45 is cheaper."]))
    sl.append(std('ex','Better buy: 3 buns for £1.80 or 4 buns for £2.00?',ST('£1.80 ÷ 3 = 60p each','£2.00 ÷ 4 = 50p each',('4 buns is the better buy',G),fs=70),[],["Which is the better buy, 3 buns for £1.80, or 4 buns for £2.00? £1.80 divided by 3 is 60 pence each. £2.00 divided by 4 is 50 pence each. So 4 buns is the better buy."]))
    sl.append(std('turn','Which is cheaper: £6.99 or £6.89?',ST('Both £6','89p is less than 99p',y0=330),[('Answer: £6.89',G)],["Now it's your turn. Which is cheaper, £6.99 or £6.89? Think about it.","The answer is £6.89. Both are 6 pounds, and 89 pence is less than 99 pence."],think=True))
    sl.append(std('turn','Better buy: 2 pens for £1.20 or 3 pens for £1.50?',ST('£1.20 ÷ 2 = 60p each','£1.50 ÷ 3 = 50p each',y0=330,fs=70),[('Answer: 3 pens',G)],["Here is another one. Which is the better buy, 2 pens for £1.20, or 3 pens for £1.50? Think about it.","The answer is 3 pens. 50 pence each is cheaper than 60 pence each."],think=True))
    sl.append(real2('Juice','One shop sells juice for £1.45 and another sells it for £1.54. Which is cheaper?','£1.45 or £1.54?','£1.45','45p is less than 54p'))
    sl.append(real2('Stickers','5 stickers cost £1.00. 4 stickers cost £1.00. Which is the better buy?','5 or 4 for £1?','5 stickers','More stickers for the same price'))
    sl.append(real2('Cakes','2 cakes cost £1.20, or 3 cakes cost £1.50. Which is the better buy?','60p or 50p each?','3 cakes','£1.50 ÷ 3 = 50p each'))
    sl.append(real2('Pencils','4 pencils cost £2.00, or 6 pencils cost £2.40. Which is the better buy?','50p or 40p each?','6 pencils','£2.40 ÷ 6 = 40p each'))
    sl.append(mis2('Mistake 1: comparing only the pence',ST('£2.35','£2.53'),'Many students may only look at the pence when the pounds differ','Always compare the pounds first','Pounds first, then pence',"Let's look at some common mistakes. Many students may only look at the pence. But we must always compare the pounds first, and then the pence."))
    sl.append(mis2('Mistake 2: choosing the lower total',ST('3 buns for £1.80','4 buns for £2.00'),'Many students may pick 3 buns for £1.80 because the price is lower','The buns are different amounts, so find the cost of 1','4 buns: 50p each',"Many students may pick 3 buns because the price is lower. But the amounts are different, so we must find the cost of 1 bun. 4 buns costs 50 pence each, which is cheaper."))
    sl.append(mis2('Mistake 3: forgetting to divide',ST('£2.40 for 6','£2.00 for 4'),'Many students may compare £2.40 and £2.00 without dividing','Divide the price by the number','40p each, 50p each',"Many students may compare £2.40 and £2.00 without dividing. But we divide the price by the number of items. That gives 40 pence each and 50 pence each."))
    sl.append(mk_recap('Best buy',['Compare the pounds first','Then compare the pence','For different amounts, find the cost of 1','The lowest cost for 1 is the best buy'],"Compare the pounds first, then the pence. For different amounts, find the cost of 1. The lowest cost for 1 is the best buy."))
    return sl
def L4():
    sl=[]
    sl.append(welcome('Planning what to spend','Money','how to add prices and check what we can afford'))
    sl.append(std('learn','Let’s remember: adding pounds',ST(('£1.50 + £2.50 = £4.00',G)),[],["Let's remember something first. £1.50 plus £2.50 is 4 pounds. The 50 pence and 50 pence make another pound."]))
    sl.append(std('learn','Let’s remember: money left',ST(('£5 − £4 = £1',G)),[],["To find the money left, we take the cost away. £5 minus £4 is £1."]))
    Q='Can you buy all three items with £10?'
    sl.append(std('learn',Q,ST('You have £10','Book £4.50','Pen £1.20','Ruler £2.30',fs=76,gap=100),[],["Let's plan what to spend. We have 10 pounds. A book costs £4.50, a pen costs £1.20 and a ruler costs £2.30. Can we buy all three?"]))
    sl.append(std('learn',Q,ST('£4.50 + £1.20 = £5.70','£5.70 + £2.30 = £8.00',fs=76),[],["First we add the prices. £4.50 plus £1.20 is £5.70. Then £5.70 plus £2.30 is £8.00."]))
    sl.append(std('learn',Q,ST('Total: £8.00','£8.00 is less than £10','Yes, we can afford them',fs=76),[],["The total is £8.00. That is less than the 10 pounds we have, so yes, we can afford all three."]))
    sl.append(std('learn',Q,ST('£10.00 − £8.00 = £2.00',('Money left: £2.00',G),fs=76),[],["How much is left? £10 minus £8 is £2. We have 2 pounds left."]))
    sl.append(std('ex','How much is left from £5?',ST('Juice £1.80, sandwich £2.40','£1.80 + £2.40 = £4.20','£5.00 − £4.20 = 80p',('80p left',G),fs=70),[],["Let's try another one. We have 5 pounds. Juice costs £1.80 and a sandwich costs £2.40. £1.80 plus £2.40 is £4.20. 5 pounds minus £4.20 is 80 pence. We have 80 pence left."]))
    sl.append(std('ex','Can you buy both with £10?',ST('Kite £6.50, ball £4.00','£6.50 + £4.00 = £10.50','£10.50 is more than £10',('No, you are 50p short',G),fs=70),[],["We have 10 pounds. A kite costs £6.50 and a ball costs £4.00. Together that is £10.50, which is more than 10 pounds. So no, we are 50 pence short."]))
    sl.append(std('turn','Can you buy both with £8?',ST('Cap £3.50, scarf £4.20','£3.50 + £4.20 = £7.70',y0=330),[('Answer: Yes, with 30p left',G)],["Now it's your turn. We have 8 pounds. A cap costs £3.50 and a scarf costs £4.20. Can we buy both? Think about it.","The answer is yes. £3.50 plus £4.20 is £7.70, so we have 30 pence left."],think=True))
    sl.append(std('turn','How much is left from £6?',ST('Pie £2.60, drink £1.90','£2.60 + £1.90 = £4.50',y0=330),[('Answer: £1.50 left',G)],["Here is another one. We have 6 pounds. A pie costs £2.60 and a drink costs £1.90. How much is left? Think about it.","The answer is £1.50. The total is £4.50, and 6 pounds minus £4.50 is £1.50."],think=True))
    sl.append(real2('Party','You have £10. Balloons cost £3.20 and a cake costs £5.50. How much is left?','£10 − £8.70 = ?','£1.30','£3.20 + £5.50 = £8.70'))
    sl.append(real2('School shop','You have £2. A pencil costs 75p and a rubber costs 60p. Can you buy both?','75p + 60p = ?','Yes, 65p left','Total £1.35, and £2 − £1.35 = 65p'))
    sl.append(real2('Zoo','You have £20. Two tickets cost £7.50 each. Is there enough money?','2 × £7.50 = ?','Yes, £5 left','2 × £7.50 = £15, and £20 − £15 = £5'))
    sl.append(real2('Snacks','You have £3. A bar costs £1.45 and a drink costs £1.65. Can you buy both?','£1.45 + £1.65 = ?','No','The total is £3.10, which is more than £3'))
    sl.append(mis2('Mistake 1: forgetting an item',ST('Book + pen + ruler'),'Many students may only add two of the three prices','Add every item you want to buy','£8.00 altogether',"Let's look at some common mistakes. Many students may only add two of the three prices. But we must add every item we want to buy. The total is £8.00."))
    sl.append(mis2('Mistake 2: not comparing to the money you have',ST('Total: £10.50','You have £10'),'Many students may find the total but not compare it with the money they have','Compare the total with the money you have','£10.50 is more than £10',"Many students may find the total but forget to compare it with the money they have. £10.50 is more than 10 pounds, so we cannot afford both."))
    sl.append(mis2('Mistake 3: adding pounds and pence badly',ST('£3.50 + £4.20'),'Many students may add £3.50 and £4.20 and write £7.7','Money has 2 digits after the point','£7.70',"Many students may write £7.7. But money has two digits after the point. The total is £7.70."))
    sl.append(mk_recap('Planning what to spend',['Add the prices of every item','Compare the total with the money you have','Take the total away to find what is left','Write money with 2 digits after the point'],"Add the prices of every item. Compare the total with the money you have. Take the total away to find what is left. Write money with two digits after the point."))
    return sl
