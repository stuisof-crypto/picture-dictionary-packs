# gl/ — everyday-word glossaries (English → native language)

Machine-built from the Open Multilingual Wordnet 1.4 / 2.0 (via NLTK) and
Princeton WordNet 3.0: for each English word, its most frequent sense and up to
two lemmas in the target language. Not reviewed by people; senses can be wrong.
zht.json is zh.json converted to Traditional script with OpenCC.

Sources and licences: see https://omwn.org/ (each wordnet keeps its own open
licence, e.g. CC BY, CC BY-SA, MIT) and https://wordnet.princeton.edu/license-and-commercial-use.
Hand-written (machine, unreviewed) glosses of the 1,458 core words for languages
OMW lacks come from tool/gl/<code>.txt, merged by tool/gl_merge.py.
Generators: tool/gl_omw.py and tool/gl_merge.py in the app repository.
