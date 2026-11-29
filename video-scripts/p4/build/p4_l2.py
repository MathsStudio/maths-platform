from p4eng import *
G=GREEN
Q='What is the value of the 6 in 463?'
H3=('Hundreds','Tens','Ones'); P3=('100','10','1')
def h(d,**k): return v_hto(list(d),**k)
STAT=dict(hs=-9,ds=-9)
sl=[]
sl.append(title('Place value','Numbers to 1,000',"Welcome to MathsStudio. Today we are learning about place value in 3-digit numbers, hundreds, tens and ones."))
sl.append(std('learn','You already know 2-digit numbers',v_hto('47',heads=('Tens','Ones'),places=('10','1'),hs=0.3,ds=1.5,ps=3.5,cw=520),
  [('47 = 4 tens + 7 ones',G)],["You already know 2-digit numbers. Look at 47. The 4 is in the tens column, so it means 4 tens. The 7 is in the ones column, so it means 7 ones."]))
sl.append(std('learn','Remember: 10 of one makes 1 of the next',v_stack([('10 ones make 1 ten',INK),('10 tens make 1 hundred',INK),('So we need a new column on the left: hundreds',G)],y0=360,gap=140,fs=84,start=1.0,step=3.2),
  [],["Remember, 10 ones make 1 ten. And 10 tens make 1 hundred. So for bigger numbers we need one more column on the left, the hundreds."]))
sl.append(std('learn',Q,h('463',heads=H3,hs=1.0,ds=99,cw=480),[('Start on the right, with the ones',INK)],
  ["Let's look at this question. What is the value of the 6 in 463? We use a place value chart again. We start on the right with the ones, then the tens, then the hundreds."]))
sl.append(std('learn',Q,h('463',heads=H3,hs=-9,ds=0.8,cw=480),[('Write the number in the chart, one digit in each column',INK)],
  ["Now write the number in the chart, one digit in each column. 4 goes in the hundreds, 6 goes in the tens, and 3 goes in the ones."]))
sl.append(std('learn',Q,h('463',heads=H3,hs=-9,ds=-9,ps=1.0,places=P3,cw=480),[('Each column is 10 times bigger than the column on its right',G)],
  ["Look at the value of each column. Ones are worth 1. Tens are worth 10. Hundreds are worth 100. Each column is 10 times bigger than the column on its right."]))
sl.append(std('learn',Q,h('463',heads=H3,hs=-9,ds=-9,ps=-9,places=P3,hi=1,hi_at=0.4,label='6 is in the tens column',lab_at=1.0,cw=480),[('The 6 means 6 tens',INK),('6 × 10 = 60',G)],
  ["Now find the 6. It is in the tens column. So the 6 means 6 tens. 6 times 10 is 60. The value of the 6 is 60."]))
def ex(num,hi,lab,l1,l2,q,narr,extra=None):
    ls=[(l1,INK)]+([(extra,INK)] if extra else [])+[(l2,G)]
    return std('ex',q,h(num,heads=H3,hs=-9,ds=-9,hi=hi,hi_at=0.4,label=lab,lab_at=1.2,cw=480),ls,[narr])
sl.append(ex('287',1,'8 is in the tens column','The 8 means 8 tens','8 × 10 = 80','What is the value of the 8 in 287?',"Let's try another one. What is the value of the 8 in 287? The 8 is in the tens column, so it means 8 tens. 8 times 10 is 80."))
sl.append(ex('705',0,'7 is in the hundreds column','The 7 means 7 hundreds','7 × 100 = 700','What is the value of the 7 in 705?',"What is the value of the 7 in 705? The 7 is in the hundreds column, so it means 7 hundreds. 7 times 100 is 700. Notice the 0 in the tens column. It means no tens, but it holds the place so the 7 stays in the hundreds.",extra='The 0 holds the tens place'))
def turn(num,hi,q,ans,l1,l2,n1,n2):
    return std('turn',q,h(num,heads=H3,hs=-9,ds=-9,hi=hi,hi_at=0.2,cw=480),[('Answer: '+ans,G),(l1,INK),(l2,G)],[n1,n2],think=True)
sl.append(turn('391',1,'What is the value of the 9 in 391?','90','The 9 is in the tens column','9 × 10 = 90',
  "Now it's your turn. What is the value of the 9 in 391? Think about it.","The answer is 90. Did you get the same? The 9 is in the tens column, so it means 9 tens. 9 times 10 is 90."))
sl.append(turn('512',0,'What is the value of the 5 in 512?','500','The 5 is in the hundreds column','5 × 100 = 500',
  "Here is another one. What is the value of the 5 in 512? Think about it.","The answer is 500. The 5 is in the hundreds column, so it means 5 hundreds. 5 times 100 is 500."))
sl.append(real('School pupils','A school has 342 pupils. What is the 4 worth?','342 = 300 + 40 + 2','40','The 4 is in the tens column: 4 × 10 = 40',
  ["Place value is useful in real life. A school has 342 pupils. What is the 4 worth? Think about it.","The answer is 40. The 4 is in the tens column. 4 times 10 is 40."]))
sl.append(real('A long path','A path is 518 m long. What is the 5 worth?','518 = 500 + 10 + 8','500 m','The 5 is in the hundreds column: 5 × 100 = 500',
  ["A path is 518 metres long. What is the 5 worth? Think about it.","The answer is 500 metres. The 5 is in the hundreds column. 5 times 100 is 500."]))
sl.append(real('Library books','A library has 809 books. What is the 0 worth?','809 = 800 + 0 + 9','0','The 0 means no tens, but it holds the tens place',
  ["A library has 809 books. What is the 0 worth? Think about it.","The answer is 0. There are no tens, but the 0 holds the tens place. Without it, the number would be 89, not 809."]))
sl.append(real('Train seats','A train has 176 seats. What is the 7 worth?','176 = 100 + 70 + 6','70 seats','The 7 is in the tens column: 7 × 10 = 70',
  ["A train has 176 seats. What is the 7 worth? Think about it.","The answer is 70. The 7 is in the tens column. 7 times 10 is 70."]))
def mis(title_,num,hi,w,y,r,n):
    return mistake(title_,h(num,heads=H3,hs=-9,ds=-9,hi=hi,hi_at=0,cw=480),w,y,r,n)
sl.append(mis('Mistake 1: reading the digit alone','463',1,'Many students may read the digit alone and write 6','The 6 is in the tens column','6 × 10 = 60',
  "Let's look at some common mistakes. Many students may read the digit alone and write 6. But the 6 is in the tens column. 6 times 10 is 60."))
sl.append(mis('Mistake 2: mixing up the columns','463',1,'Many students may mix up the columns and write 600','Hundreds is the left column. The 6 is in the middle, the tens','6 × 10 = 60',
  "Many students may mix up the columns and write 600. Remember, the hundreds column is on the left. The 6 is in the middle, in the tens column. So the value is 60."))
sl.append(mis('Mistake 3: leaving out the zero','506',1,'Many students may write 56 for 5 hundreds and 6 ones','The 0 holds the tens place','500 + 0 + 6 = 506',
  "Many students may leave out the zero and write 56 for 5 hundreds and 6 ones. But the zero holds the tens place. 500 plus 0 plus 6 makes 506."))
sl.append(recap('Place value: numbers to 1,000',['Every digit has a place, and the place tells us what the digit is worth','Each column is 10 times bigger than the column on its right','Zero holds the place','10 tens make 100, and 10 hundreds make 1,000'],
  "Let's recap. Every digit has a place, and the place tells us what the digit is worth. Each column is 10 times bigger than the column on its right. Zero holds the place. And 10 tens make 100, and 10 hundreds make 1,000."))
