repeated=open('repeated.txt','r')
updated=open('updated.txt','w')
line_seen_so_far=set()
for line in repeated:
    if line not in line_seen_so_far:
        updated.write(line)
        line_seen_so_far.add(line)
repeated.close()
updated.close()



