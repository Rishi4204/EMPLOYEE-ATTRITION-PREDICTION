{
  "best_model": "Logistic Regression",
  "models": [
    {
      "name": "Logistic Regression",
      "accuracy": 0.775,
      "precision": 0.36,
      "recall": 0.8181818181818182,
      "f1": 0.5,
      "roc_auc": 0.8392621870882742,
      "cv_mean": 0.6915824915824915,
      "cv_std": 0.08941178716871377,
      "confusion": [
        [
          53,
          16
        ],
        [
          2,
          9
        ]
      ],
      "report": {
        "0": {
          "precision": 0.9636363636363636,
          "recall": 0.7681159420289855,
          "f1-score": 0.8548387096774194,
          "support": 69.0
        },
        "1": {
          "precision": 0.36,
          "recall": 0.8181818181818182,
          "f1-score": 0.5,
          "support": 11.0
        },
        "accuracy": 0.775,
        "macro avg": {
          "precision": 0.6618181818181819,
          "recall": 0.7931488801054019,
          "f1-score": 0.6774193548387097,
          "support": 80.0
        },
        "weighted avg": {
          "precision": 0.8806363636363634,
          "recall": 0.775,
          "f1-score": 0.8060483870967742,
          "support": 80.0
        }
      }
    },
    {
      "name": "Random Forest",
      "accuracy": 0.875,
      "precision": 1.0,
      "recall": 0.09090909090909091,
      "f1": 0.16666666666666666,
      "roc_auc": 0.7463768115942029,
      "cv_mean": 0.6136195286195287,
      "cv_std": 0.083709290359138,
      "confusion": [
        [
          69,
          0
        ],
        [
          10,
          1
        ]
      ],
      "report": {
        "0": {
          "precision": 0.8734177215189873,
          "recall": 1.0,
          "f1-score": 0.9324324324324325,
          "support": 69.0
        },
        "1": {
          "precision": 1.0,
          "recall": 0.09090909090909091,
          "f1-score": 0.16666666666666666,
          "support": 11.0
        },
        "accuracy": 0.875,
        "macro avg": {
          "precision": 0.9367088607594937,
          "recall": 0.5454545454545454,
          "f1-score": 0.5495495495495496,
          "support": 80.0
        },
        "weighted avg": {
          "precision": 0.8908227848101266,
          "recall": 0.875,
          "f1-score": 0.8271396396396395,
          "support": 80.0
        }
      }
    },
    {
      "name": "Gradient Boosting",
      "accuracy": 0.875,
      "precision": 0.6,
      "recall": 0.2727272727272727,
      "f1": 0.375,
      "roc_auc": 0.7997364953886693,
      "cv_mean": 0.563973063973064,
      "cv_std": 0.04140072597583898,
      "confusion": [
        [
          67,
          2
        ],
        [
          8,
          3
        ]
      ],
      "report": {
        "0": {
          "precision": 0.8933333333333333,
          "recall": 0.9710144927536232,
          "f1-score": 0.9305555555555556,
          "support": 69.0
        },
        "1": {
          "precision": 0.6,
          "recall": 0.2727272727272727,
          "f1-score": 0.375,
          "support": 11.0
        },
        "accuracy": 0.875,
        "macro avg": {
          "precision": 0.7466666666666666,
          "recall": 0.621870882740448,
          "f1-score": 0.6527777777777778,
          "support": 80.0
        },
        "weighted avg": {
          "precision": 0.853,
          "recall": 0.875,
          "f1-score": 0.8541666666666666,
          "support": 80.0
        }
      }
    }
  ],
  "top_features": [
    {
      "feature": "cat__EducationField_Marketing",
      "importance": 1.1656043568068526
    },
    {
      "feature": "num__TotalWorkingYears",
      "importance": 1.0065052203738052
    },
    {
      "feature": "cat__JobRole_Research Director",
      "importance": 0.9534910112488838
    },
    {
      "feature": "cat__JobRole_Human Resources",
      "importance": 0.8482604048669071
    },
    {
      "feature": "cat__EducationField_Technical Degree",
      "importance": 0.8117314898126766
    },
    {
      "feature": "cat__JobRole_Sales Representative",
      "importance": 0.7519240829815661
    },
    {
      "feature": "cat__JobRole_Manager",
      "importance": 0.7249957941321215
    },
    {
      "feature": "cat__MaritalStatus_Divorced",
      "importance": 0.7016971190967835
    },
    {
      "feature": "cat__JobRole_Research Scientist",
      "importance": 0.6680925332918023
    },
    {
      "feature": "cat__JobRole_Healthcare Representative",
      "importance": 0.6373070621216287
    },
    {
      "feature": "num__YearsInCurrentRole",
      "importance": 0.6023272905277312
    },
    {
      "feature": "cat__JobRole_Sales Executive",
      "importance": 0.6015868503113118
    },
    {
      "feature": "cat__BusinessTravel_Travel_Frequently",
      "importance": 0.5885105841324553
    },
    {
      "feature": "cat__MaritalStatus_Single",
      "importance": 0.5854303718227084
    },
    {
      "feature": "num__PercentSalaryHike",
      "importance": 0.5643522015277912
    }
  ],
  "generated_at": "2026-07-13T10:45:20.630231"
}