import argparse
import json
from pathlib import Path

import yaml
from datasets import Dataset
from setfit import SetFitModel, Trainer, TrainingArguments
from sklearn.metrics import classification_report


def load(path, tf, lf):
    rows = [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]
    return Dataset.from_dict({"text": [r[tf] for r in rows], "label": [r[lf] for r in rows]})


def main(cfg_path: str) -> None:
    cfg = yaml.safe_load(Path(cfg_path).read_text())
    train = load(cfg["train_file"], cfg["text_field"], cfg["label_field"])
    val = load(cfg["val_file"], cfg["text_field"], cfg["label_field"])
    labels = sorted(set(train["label"]))
    model = SetFitModel.from_pretrained(cfg["base_model"], labels=labels)
    args = TrainingArguments(batch_size=cfg["batch_size"], num_epochs=cfg["num_epochs"],
                             num_iterations=cfg["num_iterations"], seed=cfg["seed"])
    trainer = Trainer(model=model, args=args, train_dataset=train, eval_dataset=val)
    trainer.train()
    preds = model.predict(val["text"])
    print(classification_report(val["label"], list(preds), digits=3))  # macro-F1 for paper
    model.save_pretrained(cfg["output_dir"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True)
    main(p.parse_args().config)
