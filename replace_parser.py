from pathlib import Path
import re

path = Path(r"d:\AI\GithubCert\AI_Cert\copilot_ontap.html")
text = path.read_text(encoding='utf-8')
pattern = re.compile(r"    function parseQuestions\(text\) \{.*?    \}\n\n    const allQuestions = parseQuestions\(rawContent\);", re.S)
new_func = """    function parseQuestions(text) {
      const blocks = text
        .split(/\\n\\s*\\n?________________________________________\\s*\\n?/)
        .map((block) => block.trim())
        .filter(Boolean);

      const englishQuestionPattern = /^(What|How|When|Which|In what|Are there|A team|GitHub|What types|Why|Where|Can|How can|Identify|How do|What role|What are|What is|What percentage|Which of these|What does|In what way|If you|After you|Select|What do|Which statement|What should|When can|What content|What are the supported|What is the|What is one|What are the potential|Where is the|What kind of|What are two|What is the purpose|What is the main purpose|What is the correct way|How long does|An independent contractor|Which principle|How can|How does|What configuration|What limitation|What method|What practices|What is the best way|What types of|What is the benefit|What is a key consideration|What should|Which of the following|How can a developer|What is the process behind|What GitHub Copilot|What role does|What are slash commands|What do you check|What are the benefits|What functionality|What are the two ways|How can GitHub Copilot Chat|How does GitHub Copilot Chat|How can GitHub Copilot|How does GitHub Copilot|Why might a Generative|What are the supported|What is the primary role|Which Microsoft|Which statement|Which Copilot|What is one way|Which of these|What is the Benefit|Which GitHub Copilot|How is GitHub Copilot|What types of prompts|What kind of insights|What is zero-shot|How can the concept)/i;

      function parseEnglishSection(lines) {
        let question = '';
        const options = [];
        let answerLetters = [];

        for (const line of lines) {
          if (!question && englishQuestionPattern.test(line)) {
            question = line;
            continue;
          }

          if (/^[A-E]\\./.test(line)) {
            options.push(line.replace(/^[A-E]\\./, '').trim());
            continue;
          }

          if (line.startsWith('->')) {
            answerLetters = line.replace(/^->\\s*/, '').split(',').map((item) => item.trim()).filter(Boolean);
          }
        }

        const answer = answerLetters.length
          ? answerLetters.map((letter) => {
              const indexInOptions = letter.charCodeAt(0) - 65;
              return options[indexInOptions] ? `${letter}. ${options[indexInOptions]}` : letter;
            }).join('; ')
          : 'No answer provided';

        return { question, options, answer, answerLetters };
      }

      function parseVietnameseSection(lines, answerLetters) {
        let question = '';
        const options = [];

        for (const line of lines) {
          if (!question && !/^[A-E]\\./.test(line) && !line.startsWith('->') && !line.startsWith('=>')) {
            question = line;
            continue;
          }

          if (/^[A-E]\\./.test(line)) {
            options.push(line.replace(/^[A-E]\\./, '').trim());
          }
        }

        const answer = answerLetters.length
          ? answerLetters.map((letter) => {
              const indexInOptions = letter.charCodeAt(0) - 65;
              return options[indexInOptions] ? `${letter}. ${options[indexInOptions]}` : letter;
            }).join('; ')
          : 'No answer provided';

        return { question, options, answer };
      }

      return blocks.map((block, index) => {
        const lines = block.split(/\\r?\\n/).map((line) => line.trim()).filter(Boolean);
        const separatorIndex = lines.findIndex((line) => line.startsWith('=>'));
        const englishLines = separatorIndex === -1 ? lines : lines.slice(0, separatorIndex);
        const vietnameseLines = separatorIndex === -1 ? [] : lines.slice(separatorIndex + 1);

        const englishSection = parseEnglishSection(englishLines);
        const vietnameseSection = parseVietnameseSection(vietnameseLines, englishSection.answerLetters);

        return {
          question: englishSection.question || `Question ${index + 1}`,
          options: englishSection.options,
          answer: englishSection.answer,
          vietnameseQuestion: vietnameseSection.question,
          vietnameseAnswer: vietnameseSection.answer
        };
      }).filter((item) => item.question && item.question.length > 5);
    }

    const allQuestions = parseQuestions(rawContent);"""

if not pattern.search(text):
    raise SystemExit('pattern not found')

path.write_text(pattern.sub(new_func, text, count=1), encoding='utf-8')
print('updated')
