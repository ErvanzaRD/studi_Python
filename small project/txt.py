with open('data.txt','w') as doc:
    doc.write('my plan at gunadarma university for next year')
    doc.writelines(['still gain gpa 3.5>\n','join as machine leaning associate\n','join hpc assistant and try to lead it on teaching\n','make a blog study for math and the name is evan.blog\n','make a game to exercise cartesian skill\n','and if can i want to get my first work\n'])

    doc.close()

with open('data.txt','a') as bx:
    bx.write('can speak english fluently')

    bx.close()

with open('data.txt','a') as nnn:
    nnn.writelines(['follow onmipa olympiad in mathematics\n','join competion gemastik\n','join robotic ug if perhaps\n','make my first robot if small not problem'])
    nnn.close()

with open('data.txt','r') as pp:
    # print(pp.readlines())
    print(pp.readline())
    print(pp.readline())
    # print(pp.read())

    pp.close()