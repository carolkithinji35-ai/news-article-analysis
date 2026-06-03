import re


def count_specific_word(text, search_word):

    # Takes a string and a search word, returning the count

    # extract clean words into a list, ignoring punctuation
    pattern = r'\b\w+\b'
    words_list = re.findall(pattern, text.lower())
    target = search_word.lower()

    count = 0

    for word in words_list:
        if word == target:
            count += 1
        else:
            pass

    return count


def identify_most_common_word(text):

    # most frequent word as a string
    pattern = r'\b\w+\b'
    words_list = re.findall(pattern, text.lower())
    if not words_list:
        return ""

    # track how many times a word is used using a dict
    word_frequencies = {}
    for word in words_list:
        if word in word_frequencies:
            word_frequencies[word] += 1
        else:
            word_frequencies[word] = 1

    most_common_word = ""
    max_count = 0

    for word, count in word_frequencies.items():
        if count > max_count:
            max_count = count
            most_common_word = word

    return most_common_word


def calculate_average_word_length(text):
    # the average word length .

    words_list = re.findall(r'\b\w+\b', text)
    if not words_list:
        return 0.0

    total_characters = 0
    for word in words_list:
        total_characters += len(word)

    return float(total_characters / len(words_list))


def count_paragraphs(text):

    #  number of paragraphs.

    paragraphs_list = re.split(r'\n\s*\n', text)
    paragraph_count = 0

    for paragraph in paragraphs_list:
        if paragraph.strip():
            paragraph_count += 1

    return int(paragraph_count)


def count_sentences(text):

    #  number of sentences as int using regex sentence boundaries.

    sentences_list = re.split(r'[.!?]', text)
    sentence_count = 0

    for sentence in sentences_list:
        if sentence.strip():
            sentence_count += 1

    return int(sentence_count)


def main():
    news_article = """
    ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation

    ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the “Apple Pie Master,” this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.

    At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. "Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward," Doe stated.

    The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. “This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results,” Doe explained.

    Unpacking the Technology

    The heart of the Apple Pie Master lies in its advanced artificial intelligence system. This system is programmed to perform tasks such as peeling and slicing apples, mixing ingredients, and rolling out pie crusts. According to ACME Inc.'s head of product development, Dr. Emily Clark, “The AI not only replicates human actions but learns from each pie made, adjusting its techniques to improve the next one.”

    Another innovative feature of the Apple Pie Master is its real-time monitoring capabilities. Cameras and sensors inside the machine provide continuous feedback during the pie-making process, allowing the AI to make micro-adjustments to the temperature and cooking times as needed. This ensures that each pie is baked to golden perfection.

    User-Friendly Features

    ACME Inc. has designed the Apple Pie Master with user experience in mind. The machine features a sleek, user-friendly interface with pre-programmed settings for different pie recipes. Users can select options for crust type, spice levels, and even the variety of apples they want to use. “We want to cater to all taste preferences, from the traditional to the adventurous,” said marketing director, Tom Nguyen.

    The machine also includes a mobile app, allowing users to start the baking process from their smartphones. This app not only controls the machine but also provides users with tips, recipes, and the option to order ingredients directly through ACME Inc.'s partners.

    Environmental and Economic Impact

    ACME Inc. is also proud of the Apple Pie Master’s environmental credentials. The machine is built from recycled materials and designed to operate with minimal energy consumption. “Sustainability is at the core of all our product designs,” emphasized environmental consultant Lisa Green, who collaborated on the project.

    Economically, the Apple Pie Master could have significant implications for both commercial and home bakers. By reducing the time and skill required to make high-quality pies, it opens up new business opportunities for small bakeries and restaurants, and it provides a cost-effective solution for busy consumers who crave homemade desserts without the fuss.

    Market Response and Availability

    The response to the Apple Pie Master has been overwhelmingly positive. Early adopters and reviewers have praised its ease of use and the quality of the pies it produces. Culinary blogger Mark Spencer commented, “It’s like having a professional baker in your kitchen. The pies are consistently excellent, with perfectly flaky crusts and rich, flavorful fillings.”

    ACME Inc. plans to make the Apple Pie Master available online and in select retail stores starting next month. The company has set a competitive price point to make this innovative technology accessible to a broad audience.

    The Future of Automated Baking

    Looking ahead, ACME Inc. plans to expand its range of automated baking machines. “The Apple Pie Master is just the beginning,” said CEO Jane Doe. “We’re exploring machines for other types of desserts and complex dishes. Our vision is to automate parts of the cooking process without sacrificing the art of cooking.”

    The Apple Pie Master from ACME Inc. represents a significant advancement in the field of culinary technology. By automating the process of baking apple pies, this machine not only makes baking more accessible but also sets a new standard for the integration of technology in traditional cooking practices. As more consumers and businesses adopt this technology, it could well redefine our cooking experiences and expectations.


    """

    print("NLP STARTUP TEXT ANALYSIS DASHBOARD")

    keep_running = True
    while keep_running:
        print("Available Actions:")
        print("1. Run Full Article Analysis")
        print("2. Search for a Specific Word Count")
        print("3. Exit Program")

        # Inputvalidation
        choice = input("Enter selection (1-3): ").strip()

        #  use of Conditional Value / If-else statement
        if choice == "1":
            print("Summary Metrics:")
            print(f"Total Paragraphs:  {count_paragraphs(news_article)}")
            print(f"Total Sentences:   {count_sentences(news_article)}")
            print(
                f"Most Common Word:  '{identify_most_common_word(news_article)}'")
            print(
                f"Avg Word Length:   {calculate_average_word_length(news_article):.2f} characters")

        elif choice == "2":
            target_word = input("Enter the word you want to count: ").strip()
            if not target_word:
                print("Input error: Word cannot be empty.")
            else:
                occurrences = count_specific_word(news_article, target_word)
                print(
                    f"The word '{target_word}' appears {occurrences} time(s).")

        elif choice == "3":
            print("Exiting application. Analysis complete.")
            keep_running = False

        else:
            print("Invalid entry! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
