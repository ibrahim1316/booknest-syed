function FormField({label,name,value,onChange,type="text",required=false}){
    return(
        <div>
            <label htmlFor={name}>{label}</label>
            <input 
            id = {name}
            name = {name}
            type={type}
            value={value}
            onChange={onChange}
            required={required}
             />
        </div>
    );
}
export default FormField;