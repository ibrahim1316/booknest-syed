import ResourceManagement from "../components/ResourceManagement";

function Authors(){
    return(
        <ResourceManagement
            title="Authors"
            endpoint="/authors/"
            fields={[
                {
                    name: "name",
                    label: "Author Name",
                    required: true
                },
                {
                    name: "bio",
                    label: "Biography"
                }
            ]}
        />
    );
}

export default Authors;