x=input("Enter your name: ").lower()
y=input("Enter your partner's name: ").lower()
z='TRUE'
k='LOVE'
if 't' or 'r' or 'u' or 'e' in x and y:
  a=(x.count('t')+y.count('t'))
  b=(x.count('r')+y.count('r'))
  c=(x.count('u')+y.count('u'))
  d=(x.count('e')+y.count('e'))
  l=(a+b+c+d)
if 'l' or 'o' or 'v' or 'e' in x and y:
  e=(x.count('l')+y.count('l'))
  f=(x.count('o')+y.count('o'))
  g=(x.count('v')+y.count('v'))
  h=(x.count('e')+y.count('e'))
  i=e+f+g+h
print(f"TRue love between you are:{l}{i}%")
 








'''
z='TRUELOVE'
print(x.count('t')+y.count('t'))
print(x.count('r')+y.count('r'))
print(x.count('u')+y.count('u'))
print(x.count('e')+y.count('e'))
print(x.count('l')+y.count('l'))
print(x.count('o')+y.count('o'))
print(x.count('v')+y.count('v'))
print(x.count('e')+y.count('e'))
'''
