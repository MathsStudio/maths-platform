from p4h import *
LSH={(0,0),(1,0),(2,0),(3,0),(0,1),(0,2),(0,3)}
def L1():
    sl=[]
    sl.append(welcome('Area','Measure','how area is the space a shape covers, counted in squares'))
    sl.append(std('learn','Let’s remember: counting squares',v_grid(3,2,count_at=0.8),[('6 squares',G)],["Let's remember something first. We can count squares one by one. This shape has 6 squares."]))
    sl.append(std('learn','Let’s remember: rows',ST(('2 rows of 3',INK),('2 × 3 = 6',G)),[],["Squares in rows can be multiplied. 2 rows of 3 is 2 times 3, which is 6."]))
    Q='What is the area of this rectangle?'
    sl.append(std('learn',Q,v_grid(4,3,cy=470),[('Area is the space a shape covers',INK)],["Let's find the area of this rectangle. The area is the amount of space the shape covers."]))
    sl.append(std('learn',Q,v_grid(4,3,cy=470,count_at=0.8),[('Count the squares: 12',G)],["We can count the squares one at a time. 1, 2, 3, up to 12. There are 12 squares."]))
    sl.append(std('learn',Q,v_grid(4,3,cy=470,labs=[('4',2,-0.35,0.5),('3',-0.5,1.5,1.5)]),[('There is a quicker way: 4 × 3',INK)],["There is a quicker way. The rectangle is 4 squares across and 3 squares down. We multiply 4 times 3."]))
    sl.append(std('learn',Q,ST('4 × 3 = 12',('Area = 12 square units',G)),[],["4 times 3 is 12. The area is 12 square units."]))
    sl.append(std('ex','What is the area of this rectangle?',v_grid(5,2,cy=470,labs=[('5',2.5,-0.35,0.3),('2',-0.4,1,0.3)]),[('5 × 2 = 10',INK),('Area = 10 square units',G)],["Let's try another one. This rectangle is 5 across and 2 down. 5 times 2 is 10. The area is 10 square units."]))
    sl.append(std('ex','What is the area of this shape?',v_grid(4,4,cells=LSH,cy=470,count_at=0.8),[('Count the squares: 7',INK),('Area = 7 square units',G)],["For a shape that is not a rectangle, we count the squares. Here there are 7 squares. The area is 7 square units."]))
    sl.append(std('turn','What is the area of a rectangle 3 squares across and 6 squares down?',ST('3 × 6 = 18',y0=330),[('Answer: 18 square units',G)],["Now it's your turn. What is the area of a rectangle that is 3 squares across and 6 squares down? Think about it.","The answer is 18 square units. 3 times 6 is 18."],think=True))
    sl.append(std('turn','What is the area of a square with sides of 4 squares?',ST('4 × 4 = 16',y0=330),[('Answer: 16 square units',G)],["Here is another one. What is the area of a square with sides of 4 squares? Think about it.","The answer is 16 square units. 4 times 4 is 16."],think=True))
    sl.append(real2('Floor tiles','A floor is covered with 6 rows of 5 tiles. How many tiles are there?','6 × 5 = ?','30 tiles','6 rows of 5 is 30'))
    sl.append(real2('Chocolate','A chocolate bar has 4 rows of 6 squares. How many squares is that?','4 × 6 = ?','24 squares','4 rows of 6 is 24'))
    sl.append(real2('Garden','A garden is 8 m by 3 m. What is the area in square metres?','8 × 3 = ?','24 square metres','Length times width'))
    sl.append(real2('Poster','A poster is 5 cm by 4 cm on a grid. What is its area?','5 × 4 = ?','20 square cm','Length times width'))
    sl.append(mis2('Mistake 1: counting only the edge',v_grid(4,3,cy=470),'Many students may count only the squares around the edge and write 10','Count every square, including the middle','12 squares',"Let's look at some common mistakes. Many students may count only the squares around the edge and write 10. But we must count every square, including the middle. The area is 12."))
    sl.append(mis2('Mistake 2: adding instead of multiplying',ST('4 across, 3 down'),'Many students may add 4 and 3 and write 7','Area means rows times columns','4 × 3 = 12',"Many students may add 4 and 3 and write 7. But area means rows times columns. 4 times 3 is 12."))
    sl.append(mis2('Mistake 3: missing squares',v_grid(4,4,cells=LSH,cy=470),'Many students may miss a square when counting and write 6','Count carefully, and tick each square','7 squares',"Many students may miss a square when counting and write 6. But we should count carefully, and mark each square. There are 7 squares."))
    sl.append(mk_recap('Area',['Area is the space a shape covers','Count the squares inside the shape','For a rectangle, multiply across by down','Area is measured in square units'],"Area is the space a shape covers. Count the squares inside the shape. For a rectangle, multiply across by down. Area is measured in square units."))
    return sl
def L2():
    sl=[]
    sl.append(welcome('Length','Measure','how to measure and change between metres and centimetres'))
    sl.append(std('learn','Let’s remember: reading a ruler',v_nline_(0,10,1,[(7,'7 cm',1.0,None)],le=1),[('The pencil is 7 cm long',INK)],["Let's remember something first. On a ruler, we read the number the end of the pencil reaches. This pencil is 7 centimetres long."]))
    sl.append(std('learn','Let’s remember: multiplying by 100',ST(('3 × 100 = 300',G),('Each digit moves 2 places left',INK)),[],["To multiply by 100, each digit moves two places to the left. 3 times 100 is 300."]))
    Q='How many centimetres are in 3 m?'
    sl.append(std('learn',Q,ST(('1 m = 100 cm',G),('m is metres, cm is centimetres',INK)),[],["Let's change 3 metres into centimetres. There are 100 centimetres in 1 metre."]))
    sl.append(std('learn',Q,ST('1 m = 100 cm','3 m = 3 × 100 cm'),[],["So 3 metres is 3 times 100 centimetres."]))
    sl.append(std('learn',Q,ST('3 × 100 = 300',('3 m = 300 cm',G)),[],["3 times 100 is 300. So 3 metres is 300 centimetres."]))
    sl.append(std('learn','Change 450 cm into metres',ST('100 cm = 1 m','450 cm = 400 cm + 50 cm',('450 cm = 4 m 50 cm',G),fs=76),[],["Now the other way. Change 450 centimetres into metres. 400 centimetres is 4 metres, and there are 50 centimetres left. So 450 centimetres is 4 metres 50 centimetres."]))
    sl.append(std('ex','How many centimetres are in 5 m?',ST('5 × 100 = 500',('5 m = 500 cm',G)),[],["Let's try another one. How many centimetres are in 5 metres? 5 times 100 is 500. So 5 metres is 500 centimetres."]))
    sl.append(std('ex','Change 250 cm into metres',ST('250 cm = 200 cm + 50 cm',('250 cm = 2 m 50 cm',G)),[],["Change 250 centimetres into metres. 200 centimetres is 2 metres, and there are 50 centimetres left. So 250 centimetres is 2 metres 50 centimetres."]))
    sl.append(std('turn','How many centimetres are in 8 m?',ST('8 × 100 = 800',y0=330),[('Answer: 800 cm',G)],["Now it's your turn. How many centimetres are in 8 metres? Think about it.","The answer is 800 centimetres. 8 times 100 is 800."],think=True))
    sl.append(std('turn','Change 620 cm into metres',ST('600 cm = 6 m','620 cm = 6 m 20 cm',y0=330),[('Answer: 6 m 20 cm',G)],["Here is another one. Change 620 centimetres into metres. Think about it.","The answer is 6 metres 20 centimetres. 600 centimetres is 6 metres, and 20 centimetres are left."],think=True))
    sl.append(real2('Rope','A rope is 4 m long. How long is it in centimetres?','4 m = ? cm','400 cm','4 × 100 = 400'))
    sl.append(real2('Room','A room is 5 m wide. How wide is it in centimetres?','5 m = ? cm','500 cm','5 × 100 = 500'))
    sl.append(real2('Ribbon','A ribbon is 350 cm long. How many metres is that?','350 cm = ?','3 m 50 cm','300 cm is 3 m, and 50 cm are left'))
    sl.append(real2('Bookcase','A bookcase is 190 cm tall. How many metres is that?','190 cm = ?','1 m 90 cm','100 cm is 1 m, and 90 cm are left'))
    sl.append(mis2('Mistake 1: multiplying by 10',ST('3 m','1 m = 100 cm'),'Many students may multiply by 10 and write 30 cm','There are 100 cm in 1 m','3 m = 300 cm',"Let's look at some common mistakes. Many students may multiply by 10 and write 30 centimetres. But there are 100 centimetres in 1 metre. So 3 metres is 300 centimetres."))
    sl.append(mis2('Mistake 2: forgetting to change the unit',ST('3 m','300 cm'),'Many students may write 3 cm for 3 m','The number changes when the unit changes','3 m = 300 cm',"Many students may write 3 centimetres for 3 metres. But when the unit changes, the number changes too. 3 metres is 300 centimetres."))
    sl.append(mis2('Mistake 3: splitting the centimetres wrongly',ST('450 cm'),'Many students may write 450 cm as 4 m 5 cm','The 50 stays as 50 cm','450 cm = 4 m 50 cm',"Many students may write 450 centimetres as 4 metres 5 centimetres. But the 50 stays as 50 centimetres. It is 4 metres 50 centimetres."))
    sl.append(mk_recap('Length',['There are 100 centimetres in 1 metre','To change m to cm, multiply by 100','To change cm to m, find how many 100s there are','Write the unit with every answer'],"There are 100 centimetres in 1 metre. To change metres to centimetres, multiply by 100. To change centimetres to metres, find how many hundreds there are. Always write the unit with the answer."))
    return sl
def L3():
    sl=[]
    sl.append(welcome('Perimeter','Measure','how perimeter is the distance all the way round a shape'))
    sl.append(std('learn','Let’s remember: adding lengths',ST(('5 + 3 = 8',G)),[],["Let's remember something first. We add lengths to find a total. 5 plus 3 is 8."]))
    sl.append(std('learn','Let’s remember: doubling',ST(('Double 8 = 16',G)),[],["And we can double. Double 8 is 16."]))
    Q='What is the perimeter of this rectangle?'
    sl.append(std('learn',Q,v_grid(5,3,cy=470,labs=[('5 cm',2.5,-0.4,0.3),('3 cm',-1.0,1.5,0.6)]),[('Perimeter is the distance all the way round',INK)],["Let's find the perimeter of this rectangle. The perimeter is the distance all the way round the outside."]))
    sl.append(std('learn',Q,v_grid(5,3,cy=470,edge_at=0.5,labs=[('5 cm',2.5,-0.4,0.3),('3 cm',-1.0,1.5,0.6)]),[('Add up all four sides',INK)],["We start at one corner and go all the way round. We add up all four sides."]))
    sl.append(std('learn',Q,ST('5 + 3 + 5 + 3',('= 16 cm',G)),[],["5 plus 3 plus 5 plus 3 is 16. So the perimeter is 16 centimetres."]))
    sl.append(std('learn',Q,ST('Opposite sides are equal','5 + 3 = 8, and double 8 = 16',('Perimeter = 16 cm',G),fs=76),[],["There is a shortcut. Opposite sides of a rectangle are equal. So we can add 5 and 3, and double it. Double 8 is 16."]))
    sl.append(std('ex','What is the perimeter of a square with sides of 4 cm?',ST('4 + 4 + 4 + 4 = 16',('Perimeter = 16 cm',G)),[],["Let's try another one. What is the perimeter of a square with sides of 4 centimetres? A square has 4 equal sides. 4 plus 4 plus 4 plus 4 is 16 centimetres."]))
    sl.append(std('ex','What is the perimeter of a 6 cm by 4 cm rectangle?',ST('6 + 4 = 10','Double 10 = 20',('Perimeter = 20 cm',G)),[],["What is the perimeter of a rectangle that is 6 centimetres by 4 centimetres? 6 plus 4 is 10. Double 10 is 20. The perimeter is 20 centimetres."]))
    sl.append(std('turn','What is the perimeter of a 7 cm by 3 cm rectangle?',ST('7 + 3 = 10','Double 10 = 20',y0=330),[('Answer: 20 cm',G)],["Now it's your turn. What is the perimeter of a rectangle that is 7 centimetres by 3 centimetres? Think about it.","The answer is 20 centimetres. 7 plus 3 is 10, and double 10 is 20."],think=True))
    sl.append(std('turn','What is the perimeter of a square with sides of 6 cm?',ST('6 × 4 = 24',y0=330),[('Answer: 24 cm',G)],["Here is another one. What is the perimeter of a square with sides of 6 centimetres? Think about it.","The answer is 24 centimetres. 6 times 4 is 24."],think=True))
    sl.append(real2('Garden fence','A garden is 8 m by 5 m. How long is the fence all the way round?','8 + 5 + 8 + 5','26 m','8 + 5 = 13, and double 13 is 26'))
    sl.append(real2('Photo frame','A photo frame is 20 cm by 15 cm. How long is the edge all the way round?','20 + 15 + 20 + 15','70 cm','20 + 15 = 35, and double 35 is 70'))
    sl.append(real2('Playground','A playground is 12 m by 9 m. What is the perimeter?','12 + 9 + 12 + 9','42 m','12 + 9 = 21, and double 21 is 42'))
    sl.append(real2('Picture','A square picture has sides of 10 cm. What is the perimeter?','10 + 10 + 10 + 10','40 cm','A square has 4 equal sides'))
    sl.append(mis2('Mistake 1: adding only two sides',v_grid(5,3,cy=470,labs=[('5 cm',2.5,-0.4,0.3),('3 cm',-1.0,1.5,0.6)]),'Many students may add only 5 and 3 and write 8','There are 4 sides to add','5 + 3 + 5 + 3 = 16',"Let's look at some common mistakes. Many students may add only 5 and 3 and write 8. But a rectangle has 4 sides. 5 plus 3 plus 5 plus 3 is 16."))
    sl.append(mis2('Mistake 2: finding the area instead',v_grid(5,3,cy=470,labs=[('5 cm',2.5,-0.4,0.3),('3 cm',-1.0,1.5,0.6)]),'Many students may multiply 5 and 3 and write 15','Perimeter means add the sides','5 + 3 + 5 + 3 = 16',"Many students may multiply 5 and 3 and write 15. But multiplying gives the area. For perimeter, we add the sides. The answer is 16 centimetres."))
    sl.append(mis2('Mistake 3: missing a side',ST('5 + 3 + 5'),'Many students may forget the last side and write 13','Go all the way round, back to the start','5 + 3 + 5 + 3 = 16',"Many students may forget the last side and write 13. But we must go all the way round, back to the start. The perimeter is 16 centimetres."))
    sl.append(mk_recap('Perimeter',['Perimeter is the distance all the way round','Add up the length of every side','Opposite sides of a rectangle are equal','A square has 4 equal sides'],"Perimeter is the distance all the way round a shape. Add up the length of every side. Opposite sides of a rectangle are equal. A square has 4 equal sides."))
    return sl
def L4():
    sl=[]
    sl.append(welcome('Reading a scale','Measure','how to read scales on rulers, jugs and weighing scales'))
    sl.append(std('learn','Let’s remember: counting in 100s',ST(('100, 200, 300, 400, 500',G)),[],["Let's remember something first. We can count in hundreds. 100, 200, 300, 400, 500."]))
    sl.append(std('learn','Let’s remember: the ruler',v_nline_(0,10,1,[(8,'8 cm',1.0,None)],le=1),[('Read the number the end reaches',INK)],["On a ruler, we read the number the end of the line reaches. This is 8 centimetres."]))
    Q='What does the jug show?'
    sl.append(std('learn',Q,v_jug(700,fill_at=0.0),[('Marks go up in 100s: 100, 200, 300…',INK)],["Let's read a jug. A jug measures liquid in millilitres, which we write as ml. Look at the scale. The marks go up in hundreds. 100, 200, 300, and so on."]))
    sl.append(std('learn',Q,v_jug(700,fill_at=0.0,lab=('700 ml',0.5)),[('The water reaches 700 ml',G)],["The top of the water reaches the mark for 700. So the jug shows 700 millilitres."]))
    sl.append(std('learn','What does the scale show?',v_dial(4),[('Each number is 1 kg',INK),('The needle points to 4: 4 kg',G)],["Now let's read a weighing scale. It measures in kilograms, which we write as kg. Each number is 1 kilogram. The needle points to 4. So it shows 4 kilograms."]))
    sl.append(std('learn','Always check what each mark is worth',ST('Ruler: 1 cm','Jug: 100 ml','Scale: 1 kg',('Check the units too',G)),[],["Before we read any scale, we check what each mark is worth, and which unit it uses. The ruler goes up in 1 centimetre, the jug in 100 millilitres, and the scale in 1 kilogram."]))
    sl.append(std('ex','What does the jug show?',v_jug(300,fill_at=0.0,lab=('300 ml',0.5)),[('Marks go up in 100s',INK),('The jug shows 300 ml',G)],["Let's try another one. The marks go up in hundreds, and the water reaches 300. The jug shows 300 millilitres."]))
    sl.append(std('ex','What does the scale show?',v_dial(7),[('The needle points to 7',INK),('The scale shows 7 kg',G)],["What does the scale show? The needle points to 7. The scale shows 7 kilograms."]))
    sl.append(std('turn','What does the jug show?',v_jug(900,fill_at=0.5,lab=('900 ml','ta')),[('Answer: 900 ml',G)],["Now it's your turn. What does the jug show? Think about it.","The answer is 900 millilitres. The water reaches the 900 mark."],think=True))
    sl.append(std('turn','What does the scale show?',v_dial(2),[('Answer: 2 kg',G)],["Here is another one. What does the scale show? Think about it.","The answer is 2 kilograms. The needle points to 2."],think=True))
    sl.append(real2('Cooking','A jug of milk reaches the 500 ml mark. How much milk is there?','500 ?','500 ml','The marks are in millilitres'))
    sl.append(real2('Shopping','A bag of potatoes weighs 5 kg on the scale. How heavy is it?','5 ?','5 kg','The needle points to 5'))
    sl.append(real2('Pencil','A pencil ends at the 12 cm mark on a ruler. How long is it?','12 ?','12 cm','Read the ruler at the end of the pencil'))
    sl.append(real2('Juice','A jug is filled to the 200 ml mark. How much juice is in it?','200 ?','200 ml','The marks are in millilitres'))
    sl.append(mis2('Mistake 1: reading the wrong mark',v_jug(700,fill_at=0.0),'Many students may read the nearest number above and say 800','Read the mark the water reaches','700 ml',"Let's look at some common mistakes. Many students may read the nearest number above and say 800. But we must read the mark the water reaches. It is 700 millilitres."))
    sl.append(mis2('Mistake 2: forgetting the unit',v_dial(4),'Many students may say 4 with no unit','Always write the unit: kg','4 kg',"Many students may say 4 with no unit. But we should always write the unit. The scale shows 4 kilograms."))
    sl.append(mis2('Mistake 3: counting the marks in ones',v_jug(700,fill_at=0.0),'Many students may count the 7 marks and write 7 ml','Each mark is 100 ml, so 7 marks is 700 ml','700 ml',"Many students may count 7 marks and write 7 millilitres. But each mark is 100 millilitres, so 7 marks is 700 millilitres."))
    sl.append(mk_recap('Reading a scale',['Check what each mark is worth','Read the mark that the pointer or liquid reaches','Count in the size of the steps','Write the unit with the answer'],"Check what each mark is worth. Read the mark that the pointer or liquid reaches. Count in the size of the steps. And write the unit with the answer."))
    return sl
