# PO Handler
A simple python code that restructures .po files.

This python code will restructure the generated translated .po files of Unreal Engine 5, for easy upload for pages like Lokalize.
Remember to install the polib module before starting.

! The code at the moment is not modular itself !

# How to use
1. Import your desired .po files in the same folder as the code
   1. You will need to change either the name of the file to match the ones in the code or viceversa
   2. If desired you can also change the nade of the generated output files
2. Run it

# Additional
At this moment the code will restructure for these languages:
- en, English
- es, Spanish
- it, Italian

If you wish to add more, change or remove the languages you only have to:
1. Create separate variables for the different .op files
2. Create saparate variables for the output files
3. Remember to update the po_lan variables
4. Add new entries to the entries variable
5. Add more for loops for the extract_data(x, y) method
6. Remember to also update the f.write() at the end of the code
