<h1>File Formatter – Power BI / Power Automate Text Cleaner</h1>


<h3>Overview</h3>
This project provides a lightweight text formatter that cleans .txt files exported from Power BI or Power Automate.
These files sometimes contain literal escape sequences (like \n, \t, etc.) that make the text unreadable or prevent execution.
The script fixes that by converting those escaped characters into actual line breaks and tabs, producing a readable and executable file.


<h3>How to Use</h3>
Just open the GUI and navigate to your .txt file (usually exported from Power BI / Power Automate) in the same folder.
</br>
Run the executable available in the /dist directory.

<h3>Output File</h3>
/dist/file_formatter.exe
</br>
The program will process the file and generate a clean, readable, and ready-to-use version.

<h3>Output</h3>
Produces a UTF-8 formatted .txt file.
</br>
Escaped sequences such as \n, \r, and \t become real formatting characters.
