# Language Model-Based Playlist Generation Recommender

This repository contains the implementation of an improved approach to **playlist generation using language models**. This method leverages the **popularity penalization** and **maximal marginal relevance** to generate a more novel playlist rather than ranking the top 50 most frequently occuring songs, which sometimes results in the Matthew Effect. Through the introduction of more metrics in recommendation, we have came up with a more intelligent recommendation system for playlists. This significantly contributes to the research of advancing web intelligence systems through using more context-aware features, user preference modeling and adaptive data-driven personalization.

The repository includes code for preprocessing, model training, evaluation, and generating recommendations. For more detail, please refer to the [paper](https://github.com/mayuanxin1234/CS274-Final-Project/blob/main/final%20paper.pdf) and [slides]() included in this repository. 

<a href="https://docs.google.com/presentation/d/1z0A0_Htp6L7Sf7AOXW5ib8gxgfDFFSzCyASRejQry3E/edit?usp=sharing"><img width="605" height="334" alt="Presentation @RecSys2025" src="https://github.com/user-attachments/assets/9a366394-2cde-47ec-9988-8ad6780813fc" /></a>

## Dataset used

The raw dataset used for this paper is Spotify's Million Playlist Dataset in 2020. The link to download is here: https://www.kaggle.com/datasets/himanshuwagh/spotify-million

The pre-trained model dataset is here: https://drive.google.com/uc?export=download&id=1-PTPkkxLwjxxDHmbiOEYAD0dG-G3ODzV

# To use the pre-trained model (Recommended):

## 1. Download and extract the pre-trained model

Download the pre-trained model from here: https://drive.google.com/uc?export=download&id=1-PTPkkxLwjxxDHmbiOEYAD0dG-G3ODzV



## 2. Generate the recommendations

Remember to change the output/input directory at lines 195-201 for recommend.py

Remember to change the output/input directory at lines 274-280 for recommend-mmr.py

Generate the recommendation for a playlist title using Popularity Penalization:

```bash
python3 similarity/recommend.py
```

Generate the recommendation for a playlist title using Maximal Marginal Relevance:

```bash
python3 similarity/recommend-mmr.py
```

## Results
After running the final recommend command, you should wait for a few minutes for the model to load. It will then prompt you to enter for a playlist name. Volia!


# To train the model from scratch:

## 1. Transform and pre-process the dataset

Remember to change the output/input directory at lines 10 and 11

Run:

```bash
python3 transform-dataset/json2csv.py
```

to convert the JSON slices of the dataset into user-friendly CSV files:

## 2. Embedding generation and clustering

Remember to change the output/input directory at lines 70, 71 and 72

First, playlists titles and tracks are embedded using a pre-trained SentenceBERT model and stored in a 'pickle' file:

```bash
python3 clustering-no-split/embeddings/track_embeddings_no-split.py
```

Then, the K-means clustering algorithm is applied to create the clusters, and the generated 'csv' file is modified to calculate and include the percentage of exact matches:

Remember to change the output/input directory at lines 34,35 for clustering-no-split.py

Remember to change the output/input directory at lines 52,53, 54, 55 for percent-no-split.py

```bash
python3 clustering-no-split/clusters/clustering-no-split.py clustering-no-split/clusters/percent-no-split.py
```

Apply the clean algorithm to remove miscellaneous clusters:

Remember to change the output/input directory at lines 29 and 30.

```bash
python3 clustering-no-split/clean/clean-clusters-no-split.py
```

Finally, randomly split the clusters, ensuring a representation of each cluster in both train, test and validation sets:

Remember to change the output/input directory at lines 11 and 12.

```bash
python3 clustering-no-split/split/split_represented.py
```

## 3. Fine-tuning

Train the SentenceBERT model with two loss functions (cross-entropy and triplet loss) to better capture thematic similarities:

Remember to change the output/input directory at lines 10, 11 and 12.

```bash
python3 finetuning/cross_entropy_model_finetuning.py finetuning/finetuning_triplet_loss.py
```

## 4. Generate the embeddings for playlists titles using the fine-tuned models

Remember to change the output/input directory at lines 73 and 74.

Run :

```bash
python3 embeddings/playlists_embeddings_final.py
```

to generate embeddings for playlist titles using the fine-tuned models.
> Make sure to adjust the model path to select either the triplet loss model, the cross-entropy loss model or the pretrained model.

## 5. Generate the recommendations

Remember to change the output/input directory at lines 195-201 for recommend.py

Remember to change the output/input directory at lines 274-280 for recommend-mmr.py

Generate the recommendation for a playlist title using Popularity Penalization:

```bash
python3 similarity/recommend.py
```

Generate the recommendation for a playlist title using Maximal Marginal Relevance:

```bash
python3 similarity/recommend-mmr.py
```

## Results
After running the final recommend command, you should wait for a few minutes for the model to load. It will then prompt you to enter for a playlist name. Volia!
