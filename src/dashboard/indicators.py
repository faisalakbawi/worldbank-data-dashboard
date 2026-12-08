"""The dataset definition: which indicators, which economies."""

INDICATORS = {
    "NY.GDP.PCAP.CD": "GDP per capita (current US$)",
    "SL.UEM.TOTL.ZS": "Unemployment, total (% of labor force)",
    "EN.GHG.CO2.PC.CE.AR5": "CO2 emissions per capita (t)",
    "IT.NET.USER.ZS": "Individuals using the Internet (% of population)",
}

ECONOMIES = {
    "ITA": "Italy",
    "DEU": "Germany",
    "FRA": "France",
    "ESP": "Spain",
    "EUU": "European Union",
}

YEAR_START, YEAR_END = 2000, 2024
