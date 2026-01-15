def count_words(filename,output_filename):
  word_count={}
  try:
    with open(filename,'r') as file:
      for line in file:
        for char in '-.,!?\n;:':
          line=line.replace(char," ")
        words=line.lower().split()
        for word in words:
          word_count[word]=word_count.get(word,0)+1
    with open(output_filename, 'w', encoding='utf-8') as outfile:
      for word in sorted(word_count):
        line = f"{word}: {word_count[word]}"
        print(line)
        outfile.write(line + '\n')

    print(f"\nWord count saved to '{output_filename}'")
  except:
    print("File not found")
def main():
  filename=input("Enter filename : ")
  output_filename=input("Enter output filename : ")
  count_words(filename,output_filename)
if __name__=="__main__":
  main()