import sys
import os
import json
import numpy as np

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import tensorflow as tf

MODEL_SAVE_PATH = "./my_ai_model/my_ai_model.keras"
CLASSES_SAVE_PATH = "./my_ai_model/classes.npy"
MODULE_MAP_PATH = "./dataset/training_dataset/module_map.json"

PROJECT_CATEGORIES = {
    "./projects/gpu_orders": ['AMOUNT', 'CLIENT', 'GENERAL', 'ORDER', 'PRODUCT', 'SCHEDULE'],
    "./projects/mft_manual": ['FWTRACE', 'GENERAL', 'MLXBURN', 'MST'],
    "default": ['BOOKING', 'DEVICE', 'GENERAL']
}

def predict(actual_query, project_root):
    print("Predicting the Local Expert Brain...", file=sys.stderr)
    
    if not os.path.exists(MODEL_SAVE_PATH):
        return {"module": "GENERAL", "confidence": 0.0}
    
    try:
        model = tf.keras.models.load_model(MODEL_SAVE_PATH)
        
        if os.path.exists(CLASSES_SAVE_PATH):
            expert_categories = np.load(CLASSES_SAVE_PATH)
        else:
            expert_categories = PROJECT_CATEGORIES.get(project_root, PROJECT_CATEGORIES["default"])
                        
        input_data = np.array([str(actual_query)], dtype=object)
        
        prediction = model.predict(input_data, verbose=0)
        class_idx = np.argmax(prediction[0])
        confidence = float(prediction[0][class_idx])
        
        print(f"Expert Categories : {expert_categories}", file=sys.stderr)
        print(f"len(expert_categories) : {len(expert_categories)}", file=sys.stderr)
        print(f"class_idx: {class_idx}", file=sys.stderr)
        
        if class_idx < len(expert_categories):
            predicted_module = str(expert_categories[class_idx])
        else:
            predicted_module = "GENERAL"
            
        return {"module": predicted_module, "confidence": confidence}
    except Exception as e:
        return {"module": "GENERAL", "confidence": 0.0, "error": str(e)}
    

if __name__ == "__main__":
    if len(sys.argv) > 2:
        query_arg = sys.argv[1]
        root_arg = sys.argv[2]
        result = predict(query_arg, root_arg)
        print(json.dumps(result))
    else:
        print(json.dumps({"module": "GENERAL", "confidence": 0.0}))