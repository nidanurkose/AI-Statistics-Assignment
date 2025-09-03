{
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "mh4FpeXG7eux"
      },
      "source": [
        "Assignment 01 (Descriptive Statistics & Correlation)"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "nmn-t0pE7n_w"
      },
      "source": [
        "Descriptive Statistics"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "QZ8KjO4H7pEg"
      },
      "source": [
        "1. Import NumPy, SciPy, and Pandas Libraries."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "aDE5pUkM7yQz"
      },
      "outputs": [],
      "source": [
        "import numpy as np\n",
        "import pandas as pd\n",
        "from scipy import stats"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "EmLa_FLN7y35"
      },
      "source": []
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "kS2Q_sqL74F9"
      },
      "source": [
        "2. Randomly generate 1,000 samples from the normal distribution using np.random.normal()(mean=100, standard deviation=15). Tip: Use random.seed() method from Numpy library to generate the same numbers across multiple runs."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "_wbEkort79ZN"
      },
      "outputs": [],
      "source": [
        "np.random.seed(123) \n",
        "data = np.random.normal(loc=100, scale=15, size=1000)\n",
        "\n",
        "print(data[:10])\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "QS36q6C1791f"
      },
      "source": [
        "3. Calculate the mean, median, and mode."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "ChdRMScT8Cxb"
      },
      "outputs": [],
      "source": [
        "\n",
        "mean = np.mean(data)\n",
        "\n",
        "median = np.median(data)\n",
        "\n",
        "mode = stats.mode(data)\n",
        "\n",
        "print(f\"Ortalama: {mean}\")\n",
        "print(f\"Medyan: {median}\")\n",
        "print(f\"Mod: {mode.mode[0]} (Frekans: {mode.count[0]})\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "xtRSsCsK8DPm"
      },
      "source": [
        "4. Calculate the min, max, Q1, Q3, and interquartile range."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "Ysztg6BC8Gk8"
      },
      "outputs": [],
      "source": [
        "import numpy as np\n",
        "\n",
        "np.random.seed(123) \n",
        "data = np.random.normal(loc=100, scale=15, size=1000)\n",
        "\n",
        "min_val = np.min(data)\n",
        "max_val = np.max(data)\n",
        "Q1 = np.percentile(data, 25)\n",
        "Q3 = np.percentile(data, 75)\n",
        "IQR = Q3 - Q1\n",
        "\n",
        "print(f\"Min: {min_val}\")\n",
        "print(f\"Max: {max_val}\")\n",
        "print(f\"Q1 (25. percentile): {Q1}\")\n",
        "print(f\"Q3 (75. percentile): {Q3}\")\n",
        "print(f\"IQR: {IQR}\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "DVQmeMLa8HNN"
      },
      "source": [
        "5. Calculate the variance and standard deviation."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "4OjSAies8KSy"
      },
      "outputs": [],
      "source": [
        "import numpy as np\n",
        "\n",
        "np.random.seed(123) \n",
        "data = np.random.normal(loc=100, scale=15, size=1000)\n",
        "\n",
        "variance = np.var(data)\n",
        "std_deviation = np.std(data)\n",
        "\n",
        "print(f\"Varyans: {variance}\")\n",
        "print(f\"Standart Sapma: {std_deviation}\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "q36LYajZ8N1z"
      },
      "source": [
        "6. Calculate the skewness and kurtosis."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "KKabjQyy8O1b"
      },
      "outputs": [],
      "source": [
        "import numpy as np\n",
        "from scipy import stats\n",
        "\n",
        "np.random.seed(123) \n",
        "data = np.random.normal(loc=100, scale=15, size=1000)\n",
        "\n",
        "skewness = stats.skew(data)\n",
        "kurtosis = stats.kurtosis(data)\n",
        "\n",
        "print(f\"Skewness: {skewness}\")\n",
        "print(f\"Kurtosis: {kurtosis}\")\n",
        "  "
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "5naXGdn68Swu"
      },
      "source": [
        "Correlation Calculation in NumPy"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "ayLMTvQR8Tva"
      },
      "source": [
        "7. Create an array x of integers between 10 (inclusive) and 20 (exclusive). Use np.arange()."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "L-f9phhV8XgR"
      },
      "outputs": [],
      "source": [
        "import numpy as np\n",
        "\n",
        "# 10 ile 20 arasında tamsayıları içeren x dizisini oluşturma\n",
        "x = np.arange(10, 20)\n",
        "\n",
        "print(x)\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "hDY4BBCj8X0B"
      },
      "source": [
        "8. Then use np.array() to create a second array y containing 10 arbitrary integers."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "itmwwHjC8azn"
      },
      "outputs": [],
      "source": [
        "import numpy as np\n",
        "\n",
        "\n",
        "x = np.arange(10, 20)\n",
        "\n",
        "y = np.array([23, 45, 12, 7, 89, 56, 33, 22, 71, 60])\n",
        "\n",
        "print(\"x dizisi:\", x)\n",
        "print(\"y dizisi:\", y)\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "c4ac9PQw8bP3"
      },
      "source": [
        "9. Calculate the correlation coefficient between x and y."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "qPDY9a878fCm"
      },
      "outputs": [],
      "source": [
        "import numpy as np\n",
        "\n",
        "x = np.arange(10, 20)\n",
        "y = np.array([23, 45, 12, 7, 89, 56, 33, 22, 71, 60])\n",
        "\n",
        "correlation_matrix = np.corrcoef(x, y)\n",
        "\n",
        "print(\"Korelasyon Katsayısı Matrisi:\\n\", correlation_matrix)\n"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "NO2BoT5q8fb3"
      },
      "source": [
        "Correlation Calculation in Pandas"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "LVTVdwR18irq"
      },
      "source": [
        "10. Run the code below."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "NOSfipL-8oaR"
      },
      "outputs": [],
      "source": [
        "x = pd.Series(range(10, 20))\n",
        "y = pd.Series([2, 1, 4, 5, 8, 12, 18, 25, 96, 48])\n",
        "\n",
        "correlation = x.corr(y)\n",
        "\n",
        "print(\"Korelasyon Katsayısı:\", correlation)"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "Z6rldfh88tLd"
      },
      "source": [
        "11. Calculate the Pearson's r correlation."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "GDkzzf5581CM"
      },
      "outputs": [],
      "source": [
        "mean_x = x.mean()\n",
        "mean_y = y.mean()\n",
        "\n",
        "numerator = ((x - mean_x) * (y - mean_y)).sum()\n",
        "denominator = ((x - mean_x)**2).sum() ** 0.5 * ((y - mean_y)**2).sum() ** 0.5\n",
        "\n",
        "r = numerator / denominator\n",
        "\n",
        "print(\"Pearson'ın r Korelasyonu:\", r)"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "Bf7XToUC83oJ"
      },
      "source": [
        "12. Calculate the relevant method to calculate Spearman's rho correlation."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "ni9TSMpy873y"
      },
      "outputs": [],
      "source": [
        "\n",
        "spearman_rho = x.corr(y, method='spearman')\n",
        "\n",
        "\n",
        "print(\"Spearman's rho Korelasyonu:\", spearman_rho)"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "LdytOgAd88Lp"
      },
      "source": [
        "Study wit Seaborn Dataset-Tips"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "KOMCn3YI8_QV"
      },
      "source": [
        "13. Import Seaborn Library as sns."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "pUSuwlg-9CWN"
      },
      "outputs": [],
      "source": [
        "import seaborn as sns"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "F22uvDXX9C2K"
      },
      "source": [
        "14. Load tips dataset from Seaborn Library."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "6A8L8LXS9Ga2"
      },
      "outputs": [],
      "source": [
        "tips = sns.load_dataset(\"tips\")\n",
        "\n",
        "print(tips.head())"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "ZpwtT6cO9GtF"
      },
      "source": [
        "15. Generate Descriptive Statistics including those that summarize the central tendency, dispersion."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "65vELHN09J09"
      },
      "outputs": [],
      "source": [
        "descriptive_stats = tips.describe()\n",
        "\n",
        "print(descriptive_stats)"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "v65B1WaS9KHy"
      },
      "source": [
        "16. Calculate Pairwise Pearson's r correlation of columns."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "JS0t_dFq9OZX"
      },
      "outputs": [],
      "source": [
        "correlation_matrix = tips.corr()\n",
        "\n",
        "print(correlation_matrix)"
      ]
    },
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "34vnNseX9SlO"
      },
      "source": [
        "17. Visualize mutual relationships of features by `pairplot'."
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "vongieGO9TaE"
      },
      "outputs": [],
      "source": [
        "import seaborn as sns\n",
        "import matplotlib.pyplot as plt\n",
        "\n",
        "tips = sns.load_dataset(\"tips\")\n",
        "\n",
        "sns.pairplot(tips)\n",
        "\n",
        "plt.show()"
      ]
    }
  ],
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "display_name": "Python 3",
      "name": "python3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "nbformat": 4,
  "nbformat_minor": 0
} 