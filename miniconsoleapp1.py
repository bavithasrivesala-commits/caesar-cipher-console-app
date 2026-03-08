def caesar_cipher(word,option,shift):
      ew=''
      dw=''
      if option==1:
            for i in word:
                  I=(ord(i)-97+shift)%26+97
                  ew+=chr(I)
            print('Encrypted messge:',ew)
      else:
            for i in word:
                  D=(ord(i)-97-shift)%26+97
                  dw+=chr(D)
            print('Decrypted message:',dw)
      
while True:
      print('--- Caesar Ciphar App ---')
      print('1.Encrypt message')
      print('2.Decrypt message')
      print('3.Exit')
      option=int(input('Choose Option:'))
      if option==3:
           print('Goodbye')
           break
      elif option>3:
          print('Invalid option') 
          continue  
      msg=input('Enter message:')
      shift=int(input('Enter shift:'))
      caesar_cipher(msg,option,shift)