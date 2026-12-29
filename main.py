"""One-line pancake recipe."""
import os
LINE = "Whisk 250g flour, 2 tsp baking powder, 1/2 tsp soda, 1 tbsp sugar, salt, 300ml buttermilk, 1 egg, 40g brown butter; rest 10 min lumpy, fry 1/3-cup scoops medium-low till bubbles pop, flip once."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()
