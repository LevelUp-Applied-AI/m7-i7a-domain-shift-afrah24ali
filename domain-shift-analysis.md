# Domain-Shift Analysis: App-Review Sentiment Classifier on Tech / Entertainment News

## Prediction distribution


| Label |   Count |
|  ---  |  ---    |
| positive| 128   |
| neutral| 414    |
| negative| 491   |

The model shows a strong bias toward the negative class which is likely due to patterns learned from app review data where negative sentiment is more frequently expressed in explicit language.

## Confidence distribution

Mean Confidence :0.617
median Confidence :0.585
High Confidence(>0.9) :3.6%
low Confidence(<0.6) :53.6%

The model is unreliable in more than half of the cases.
Only a very small percentage of the predictions were very confident.
This indicates a weak calibration under domain shift
The model "attempts to guess" more than it "understands".

## Five qualitative examples

Pick five articles that, together, illustrate domain shift. For each:
- Article id and a short excerpt
- Predicted label and probability
- Your interpretation: reasonable / suspicious / clearly wrong; what domain-shift pattern it exposes.

### Example 1
NEWS-0295

Text: Death of a singer (Neutral/Sad News)
prediction: negative (0.87)
Partially logical
But the reason is wrong
Real analysis:
The model mixes:
"death / collapsed / died"
 It is considered a negative review sentiment
This is a bias from the reviews data (negative words = negative sentiment)

### Example 2
NEWS-0454
prediction: positive (0.61)
The problem:
The text is descriptive (music history).
But the model exaggerates the positive because of words like:

### Example 3
NEWS-0637
prediction: negative (0.49 confidence)
This is an excellent observation
Analysis:
confidence is very low
I'm not even sure about the model.
### Example 4
NEWS-0140
prediction: negative (0.46 confidence)
Unconfident
missing "news neutrality class understanding"
### Example 5
NEWS-0539
prediction: neutral (0.58)
The closest thing to the truth
but:
Confidence is only average
The model is not stable between classes.
## Engineering judgment

The model is not prduction ready for news sentiment classification .While it performs reasonably on same neutral or descriptive articles,it shows clear domain shift effects:
strong bias toward negative prediction over sensitivity to loaded words and poor calibration with over 50% of predictions having low Confidence(<0.6).

The model was trained on app reviews where sentiment is explicit and subjective but news text is often factual and neural leading to systematic misclassification .
In  production this would result in misleading sentiment signals,especially false negative/positives on neutral news, which is unacceptable for analytics or downstream decision-making .

At minmum , this model would require confidence thresholding calibration and likely fine-tuning on in domain news data before any deployment.
