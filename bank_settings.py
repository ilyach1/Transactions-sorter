banks_regexp = {
  "chase": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s?(?:Overdraft Fee For A \$\d{1,3}(?:,\d{3})*\.\d{2})?(?P<desc>(?:.|\n)*?)(?:\(Exchg Rte\))?\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{2},\s\d{4})\s?through\s?(?P<date>\w+\s\d{2},\s\d{4})",
    "deposit": "Deposits and Additions\s?\n?\d{1,3}\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "byline bank": {
    "transaction": "(?P<date>\d{2}-\d{2})((?:.|\n)*?)\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "This statement:\s?(\w+\s\d{2},\s\d{4})",
    "deposit": "Deposit\s?\d{1,2}\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "relay": {
    "transaction": r'(?m)^(?P<desc>.+?)\n(?:(?P<method>VISA|ACH)\n)?(?P<date>[A-Z][a-z]{2}\s+\d{1,2},\s+\d{4})\s+(?P<status>Settled)\s+(?P<amount>[+-]\$\d+\.\d{2})\s+(?P<balance>\$\d+\.\d{2})$',
    "date": r"([J,F,M,A,S,O,N,D][a-z]{2}\s\d{1})\s?-\s?(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{2},\s\d{4})",
    "deposit": r"Deposits\s*\n(?P<deposits>\+\$\d+\.\d{2})"
  },
  "wintrust bank": {
    "transaction": "(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(?:Statement Ending:|Statement Date:)\s?(\w+\s\d{2},\s\d{4}|\d{2}\/\d{2}\/\d{4})",
    "deposit": "\+ Deposits and Credits \(\d{1,2}\)\s?\n?(\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "ukranian fcu": {
    "transaction": "(?P<date>(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2})\s+(?P<desc>.*?)\s+(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{1,2},\s\d{4})\sthru\s(\w+\s\d{1,2},\s\d{4})",
    "deposit": "\+ Deposits and Credits \(\d{1,2}\)\s?\n?(\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "ink CC": {
    "transaction": "(?P<date>\d{2}\/\d{1}\s?\d{1})\s?\n?(?P<desc>(?:.|\n){1,200}?)\s?\n?(?P<amount>(?:-?\$?\d{1,3}(?:,\d{3})*\.\d{2})|(?:-?\$?\.\d{2}))",
    "date": r"([0-1][0-9]\/\d{2}\/\d{2})\s-\s([0-1][0-9]\/\d{2}\/\d{2})",
    "deposit": "Payment, Credits\s?\n?-\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "bank of america": {
    "transaction": "(?P<date>\d{2}\s?\/\d{2}\s?\/\d{2})\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{1,2},\s\d{4})\sto\s(\w+\s\d{1,2},\s\d{4})",
    "deposit": "Deposits and other credits\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "first united": {
    "transaction": "(?P<date>\d{1,2}\s?\/\d{2})\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2}-?)",
    "date": "(\d{1,2}\/\d{2}\/\d{2})\sthru\s(\d{1,2}\/\d{2}\/\d{2})",
    "deposit": "Deposits/Credits\s?\n?(\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "novo": {
    "transaction": r"(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{1,2},\s\d{4})\sthru\s(\w+\s\d{1,2},\s?\s\d{4})",
    "deposit": "Deposits and other credits\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "truist": {
    "transaction": "(?P<date>\d{2}\s?\/\d{2})\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "([0-1][0-9]\/\d{2}\/\d{4})",
    "deposit": "Deposits, credits and interest\s?\+\s?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "bank of america CC": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s\n?(?P<desc>(?:.|\n)*?)\s\n?(?P<amount>-?\s?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{1,2}(,\s\d{4})?)\s?-\s?(\w+\s\d{1,2},\s\d{4})",
    "deposit": "Payments and Other Credits\s?\n?.*\s?\n?-\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "citi bank": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s?(?P<desc>(?:.+\n)*?\s?(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2})\s?(?:.+\n)*?)\s?(?=\d{2}\/\d{2})",
    "date": "([J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s-\s([J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2},\s\d{4})",
    "deposit": "Total Debits\/Credits\s?(?:\d{1,3}(?:,\d{3})*\.\d{2})\s?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "citi bank CC": {
    "transaction": "(?P<date>\d{2}\/\d{1}\s?\d{1})\s?\n?(?P<desc>(?:.|\n){1,200}?)\s?\n?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "([0-1][0-9]\/\d{2}\/\d{2})\s?-\s?([0-1][0-9]\/\d{2}\/\d{2})",
    "deposit": "Payments\s?-\s?\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "shop your way CC": {
    "transaction": "(?P<date>\d{2}\/\d{1}\s?\d{1})\s?\n?(?P<desc>(?:.|\n){1,200}?)\s?\n?(?P<amount>\$?\d{1,3}(?:,\d{3})*\.\d{2}-?)",
    "date": "(?:(?<!Next )Statement Closing Date\s?)([0-1][0-9]\/\d{2}\/\d{4})",
    "deposit": "Payments\s?-\s?\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "us bank": {
    "transaction": "(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s(?P<desc>(?:\n|.)+?)\s?\$?\s(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2}-?)",
    "date": "(\w+\s?\d{1,2},\s?\d{4})\s?\nthrough\s?\n(\w+\s?\d{1,2},\s?\d{4})",
    "deposit": "(?:Card Deposits|Other Deposits)\s?\n?\d{1,2}\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "lindell bank": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s\n?(?P<desc>.+?)\s\n?(-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "\d{1,2}\/\d{2}\/\d{2}\sthru\s\d{1,2}\/\d{2}\/\d{2}",
    "deposit": ""
  },
  "pnc bank": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s+(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})\s(?P<desc>(?:.|\n)+?)(?=\d{2}\/\d{2})",
    "date": "For the Period\s?(\d{2}\/\d{2}\/\d{4})\sto\s(\d{2}\/\d{2}\/\d{4})",
    "deposit": "ACH Additions\s?\n?\d{1,2}\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "pnc bank CC": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s?\n?(?P<desc>(?:.|\n)*?)\s?\n?\$?(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2}-?)",
    "date": "Statement period:\s?(\d{2}\/\d{2}\/\d{2})\s?-\s?(\d{2}\/\d{2}\/\d{2})",
    "deposit": "-\s?Total payments received\s?\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "first american bank": {
    "transaction": "(?P<date>\d{1,2}\/\d{2})\s?\n?(?P<desc>(?:.|\n)*?)\s?\n?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2}-?)",
    "date": "STATEMENT ENDING\s(\d{2}\/\d{2}\/\d{4})",
    "deposit": "Credit\(s\) This Period\s(\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "selfreliance": {
    "transaction": "(?P<date>\d{2}\/\d{1,2}\/\d{2,4})\s?\n?(?P<desc>(?:.|\n)*?)\s?\n?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\d{1,2})\/\d{1,2}\/(\d{2,4})",
    "deposit": "(0)"
  },
  "fifthtirdbank": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2})\s(?P<desc>(?:.+\n){1,3}?)",
    "date": "(\d{1,2}\/\d{1,2}\/\d{4})\s?-\s?(\d{1,2}\/\d{1,2}\/\d{4})",
    "deposit": "Deposits \/ Credits\s?\n?\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "fifthtirdbank CC": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s\n?(?P<desc>(?:.|\n)*?)\s\n?(?P<amount>-?\$?\s?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{1,2}(,\s\d{4})?)\s-\s(\w+\s\d{1,2},\s\d{4})",
    "deposit": "Payments & Credits\s?\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "huntington": {
    "transaction": "(?P<date>[0-1][0-9]\/[0-3]?[0-9])\s(?P<desc>(?:.|\n)+?)\s(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\d{2}\/\d{2}\/\d{2})\sto\s(\d{2}\/\d{2}\/\d{2})",
    "deposit": "Credits\s\(\+\)\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "huntington CC": {
    "transaction": "(?P<date>[0-1][0-9]\/[0-3][0-9])\s(?P<desc>(?:.+\n)+?)\s?(?P<amount>\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "Closing Date\s+(\d{2}\/\d{2}\/\d{2,4})",
    "deposit": "Credits\s\(\+\)\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "1fnbo CC": {
    "transaction": "(?P<date>[0-1]?[0-9]-[0-3][0-9])\s(?P<desc>(?:.|\n)*?)\s\$(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2}(?: CR)?)",
    "date": "Statement\sClosing\sDate\s?\.*\s?(\d{2}\/\d{2}\/\d{2})",
    "deposit": "Payments\s?\.*\s?\n?-\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "capital one": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s?\n?(?P<desc>(?:.|\n)*?)\s?\n?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "([0-1][0-9]\/)",
    "deposit": "Deposits and Additions\s?\n?\d{1,2}\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "capital one 2": {
    "transaction": "(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s?(?P<desc>(?:.+\n)+?)\s?(?P<amount>(?:\+|-)?\s?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "([J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s-\s([J,F,M,A,S,O,N,D][a-z]{2}\s\d{2},\s\d{4})",
    "deposit": "Payments\s*(-?\s\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "capital one 3": {
    "transaction":     r'^(?P<date>\d{2}\/\d{2})\s+(?P<desc>.*?)\s+\$(?P<amount>\d[\d,]*\.\d{2})\s+\$(?P<balance>\d[\d,]*\.\d{2})(?=\n\d{2}\/\d{2}\s|\nTotal\b|\nCONTINUED\b|\Z)',
    "date": "FOR PERIOD\s*(\w+\s\d{1,2},\s\d{4})",
    "deposit": "Deposits\/Credits\s*(\s\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "capital one CC": {
    "transaction": "(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s?(?P<desc>(?:.+\n){1,4})\s?(?P<amount>-?\s?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "([J,F,M,A,S,O,N,D][a-z]{2}\s\d{2},\s\d{4})\s-\s([J,F,M,A,S,O,N,D][a-z]{2}\s\d{2},\s\d{4})",
    "deposit": "Payments\s*(-?\s\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "Nordstorm CC": {
    "transaction": "(?P<date>[A-Z][a-z]{2}\s\d{1,2})\s?\n?(?P<desc>(?:.|\n)*?)\s?\n?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "([A-Z][a-z]{2})",
    "deposit": "Deposits and Additions\s?\n?\d{1,2}\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "guaranty bank": {
    "transaction": "(?P<date>\d{1,2}\/\d{2}\/\d{2})\s?(?P<desc>.*?)\s?(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2}\s-)",
    "date": "Statement Date:\s+(\d{1,2}\/\d{2}\/\d{2})",
    "deposit": "Deposits and Other Additions \(Credits\)\s+\+\s+(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "harris bank": {
    "transaction": "(?P<date>[A-Z][a-z]{2} \d{2})\n(?P<amount>\d{1,3}(?:,\d{3})*(?:\.\d{2})?)\n(?P<desc>(?:.+\n)+?)(?=[A-Z][a-z]{2} \d{2})",
    "date": "(\d{2}\/\d{2}\/\d{2}\sTO\s\d{2}\/\d{2}\/\d{2})",
    "deposit": "Deposits\n\(Plus\)\n(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "bmo bank": {
    "transaction": "(?P<date>[A-Z][a-z]{2}\s\d{2})\s(?P<amount>\d{1,3}(?:,\d{3})*(?:\.\d{2})?)\s(?P<desc>(?:.+\s){1,4}?)(?=[A-Z][a-z]{2} \d{2})",
    "date": "(\d{2}\/\d{2}\/\d{2})\sTO\s(\d{2}\/\d{2}\/\d{2})",
    "deposit": "Deposits\s\(Plus\)\s(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "bmo bank 2": {
    "transaction": "(?P<date>[A-Z][a-z]{2}\s\d{2})\s(?P<desc2>(?:.|\n)*?)?\s?(?P<amount>-?\(?\$?\d{1,3}(?:,\d{3})*(?:\.\d{2})\)?)(?P<desc>(?:.|\n)*?)(?=[A-Z][a-z]{2}\s\d{2})",
    "date": "((?:\d{2}\/\d{2}\/\d{2})|(?:\w+\s\d{2},\s\d{4}))\s(?:TO|through)\s((?:\d{2}\/\d{2}\/\d{2})|(?:\w+\s\d{2},\s\d{4}))",
    "deposit": "Deposits\s\(Plus\)\s(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "old second bank": {
    "transaction": "(?P<date>\d{1,2}\s?\/\d{2})\s?(?P<desc1>(?:.|\n)*?)\s?(?P<amount>\$?\d{1,3}(?:,\d{3})*\.\d{2}-?)(?P<desc>(?:.|\n)*?)(?=\d{1,2}\s?\/\d{2})",
    "date": "Date\s{1,2}(\d{1,2}\/\d{2}\/25)",
    "deposit": "Deposits\/Credits\s+?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
    "first merchants bank CC": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s?(?P<desc>(?:.|\n){1,200}?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": r"(?:Open Date:\s?)?([0-1][0-9]\/\d{2}\/\d{4})\s?(?:Closing Date:|-)\s?([0-1][0-9]\/\d{2}\/\d{4})",
    "deposit": "Payments\s?-\s?\$(\d{1,3}(?:,\d{3})*\.\d{2}(CR)?)"
  },
  "arvest bank": {
    "transaction": "(?P<date>\d{2}\/\d{2}\/\d{4})\s(?P<desc>(?:.|\n)*?)\s(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "Statement Ending\s+(\d{2}\/\d{2}\/\d{4})",
    "deposit": "Credit\(s\) This Period\s?\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "american express": {
    "transaction": "(?m)^(?P<date>\d{2}\/\d{2}\/\d{4})\s(?P<desc>(?:.{0,200}?\n){0,6}?)\((?P<amount>\$?\d{1,3}(?:,\d{3})*\.\d{2})\)",
    "date": "([0-1][0-9]\/\d{2})\/\d{4}\s{,2}-\s{,2}([0-1][0-9]\/\d{2})\/\d{4}",
    "deposit": "Total Credits This Period\s+\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "interra": {
    "transaction": "(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{2})\s?(?P<desc2>(?:.+\n){1,5}?)\s?(?P<amount>-?\d{1,3}(?:,\d{3})*(?:\.\d{2}))\s(?P<desc>(?:.+\n)+?)(?=[J,F,M,A,S,O,N,D][a-z]{2}\s\d{2})",
    "date": "(\d{2}\/\d{2}\/\d{2})\s-\s(\d{2}\/\d{2}\/\d{2})",
    "deposit": "Deposits\n\(Plus\)\n(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "wells fargo": {
    "transaction": "(?P<date>\d{1,2}\s?\/\d{1,2})\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{1,2},\s\d{4})",
    "deposit": "Deposits/Credits\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "amex CC": {
    "transaction": "(?P<date>\d{2}\/\d{2}\/\d{2})\s?(?P<desc>(?:.|\n)*?)\s?(?P<amount>-?\$\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "Closing Date\s?(\d{2}\/\d{2}\/\d{2})",
    "deposit": "Payments/Credits\s+(-\$\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "commerce bank": {
    "transaction": "(?P<desc>(?:Bus )?Debit Card Purchase(?: - Pin)?\s(?:.|\n)*?)\s?(?P<date>\d{2}-\d{2})\s?(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "(\w+\s\d{2},\s\d{4})",
    "deposit": "Deposits & Other Credits\s\+\s?(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "comunity first": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s(?P<desc>(?:.|\n)*?)\s(?P<amount>-?\$?\d{1,3}(?:,\d{3})*\.\d{2})",
    "date": "Statement End\s+(\d{2}\/\d{2}\/\d{4})",
    "deposit": "Deposits\/Credits\s?\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "lake forest bank": {
    "transaction": "(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{2})\s?(?P<desc>(?:.+\n){1,5}?)\s?(?P<amount>-?\$?\d{1,3}(?:,\d{3})*(?:\.\d{2}))",
    "date": "\d{2}\/\d{2}\/\d{4}",
    "deposit": "\+ Deposits and Credits\s\(\d{1,3}\)\s(\$?\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "citizens": {
    "transaction": "(?P<date>\d{2}\/\d{2})\s(?P<amount>\d{1,3}(?:,\d{3})*(?:\.\d{2})?)\s(?P<desc>(?:.+))",
    "date": "(\w+\s\d{2},\s\d{4})\s?through\s?(?P<date>\w+\s\d{2},\s\d{4})",
    "deposit": "Deposits & Credit\s\+\s(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
  "custom2 CC": {
    "transaction": "(?P<date>[A-Z][a-z]{2}\s\d{2}):\s(?P<desc>(?:.+))\s(?P<amount>\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?)",
    "date": "(\w+\s\d{2},\s\d{4})\s?-\s?(?P<date>\w+\s\d{2},\s\d{4})",
    "deposit": "(0)"
  },
  "custom3 CC": {
    "transaction": "(?P<date>\d{2}\/\d{1}\s?\d{1}):\s(?P<desc>(?:.+))\s(?P<amount>\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?)",
    "date": "(### \w+\s\d{4})",
    "deposit": "Payment, Credits:\s?\n?-\$(\d{1,3}(?:,\d{3})*\.\d{2})"
  },
    "custom us bank": {
    "transaction": "(?P<date>[J,F,M,A,S,O,N,D][a-z]{2}\s\d{1,2})\s(?P<desc>(?:\n|.)+?)\s?\$?\s?(?P<amount>\d{1,3}(?:,\d{3})*\.\d{2}-?)",
    "date": "(\w+\s\d{1,2},\s\d{4})\s–\s(\w+\s\d{1,2},\s\d{4})",
    "deposit": "Other Deposits\s?\n?\d{1,2}\s?\n?(\d{1,3}(?:,\d{3})*\.\d{2})"
  }
}